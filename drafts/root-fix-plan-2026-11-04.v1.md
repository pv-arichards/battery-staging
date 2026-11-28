# Root-fix plan: why agents keep breaking your rules and why drafts keep failing review (version 1)

Status: UNCHECKED. No separate agent has checked this file.

Plan only. Nothing in your settings, rules or memory has been changed by this file.

# PART A. Plain words

## The short version

- Your rules are sentences the model reads. Nothing makes it obey. Anthropic's own docs say so. ˢʳᶜ
- Of your one hundred thirty-one rules, one hundred twenty-nine have no program behind them that refuses a break. ˢʳᶜ
- Helpers start nearly blank. Most get your CLAUDE.md files and two kinds get none. None get your memory notes, not your voice file and not what you said in chat. ˢʳᶜ
- Your rules disagree with each other in ten places, and some are about things that are gone. Where two rules disagree, the agent breaks one of them whatever it does. ⁱⁿᶠ
- The longer a session runs, the less a rule gets followed. That is the one result from a test on Claude Code itself. It tested one easy rule, so it may not describe yours. ˢʳᶜ
- Drafts fail review because the checks you wrote are only text. A program written today finds many of the problems before a review starts, but nothing makes it run. ˢʳᶜ
- No program can find some problems: a line that does not mean what the source says, a case left out, words that are not plain. For those a different agent fills in a table first. Some will still slip through. ⁱⁿᶠ

## What the plan does

- Fix one. A few rules a program can check become things the program refuses to let through.
- Fix two. A review cannot start until the draft check passes.
- Fix three. Your rules shrink to one short list that agrees with itself. Only your answers change a rule.
- Fix four. Code puts that short list in front of every helper.
- Fix five. Long sessions get a stop: small pieces, a saved place, a fresh start.
- Fix six. Your corrections are counted before and after, to see whether any of it worked.

## Two labels you will see

- ENFORCED means a program refuses the action.
- REMINDER means the agent is only told, and may still skip it. Whatever cannot be enforced stays a reminder, and the plan says so.

## What I will not do

- I will not change or remove any of your rules without your answer. Every such change is a question below.
- I will not edit your settings file or your global rules file without your yes.
- I will not run any test without your yes.

## Order

- The first two pieces touch none of your files. They start when you say go.
- Then you answer the questions at the end of this file. All of them can be answered in any order.
- Everything after that waits on your answers and is not designed yet.

## What this plan cannot promise

- No source measures how often these fixes work in your setup. The plan counts your corrections before and after to find out. ⁱⁿᶠ
- A checker program can be wrong, and can be skipped when it crashes. Rules that need judgment stay reminders.

# PART B. For the builder

## B0. Sources, by short name

- drafts-fail = `/Users/andre.richardson/Documents/jackson-richards/drafts/why-drafts-fail-2026-11-04.md`
- research = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-why-do-claude-code-agents-keep-breaking-/record.md`
- audit = `/Users/andre.richardson/Documents/jackson-richards/drafts/instruction-load-audit-2026-11-04.md`
- mods = `/Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-04-in-this-claude-code-build-2-1-317-bundle/record.md`
- asks = `/Users/andre.richardson/Documents/jackson-richards/drafts/jackson-repeated-asks.md`
- spec1 = `/Users/andre.richardson/Documents/jackson-richards/drafts/guard-piece-1-spec.md`
- check3 = `/Users/andre.richardson/Documents/jackson-richards/checks/2026-11-04-guard-piece-1-check3.md`
- script = `/Users/andre.richardson/Documents/jackson-richards/tools/predraft_check.py`
- project = `/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md`

Citations are written short name, colon, line. The seven evidence files were read in full this session; script and project were read in full this session too. Nothing outside these files is stated as fact: anything else is marked ⁱⁿᶠ and turned into a probe in B10.

## B1. Root causes

| Cause | What is wrong | Evidence | Confidence |
|---|---|---|---|
| 1. Advisory text | Rules are context the model weighs, not enforced configuration. 129 of 131 rule units have nothing that blocks a break. Two of the four hooks that do block guard old Rubrix rules, not current ones. | research:100-102, research:37, research:36; audit:113, audit:108-110; drafts-fail:11; asks:18 | High for the mechanism. Anthropic says it outright. ˢʳᶜ |
| 2. Rule set disagrees with itself | 131 rules, 19 duplicate clusters, 10 contradictions (6 direct), 10 stale items. A direct contradiction makes one of the two rules impossible to follow. | audit:20, audit:81, audit:100, audit:121-130; drafts-fail:42; research:104 | Counts are measured ˢʳᶜ (audit:81, audit:100). That the pile causes breaks is docs guidance only: the one Claude Code test found no effect of file size, position or contradictions on one trivial rule (research:117). Impossibility of obeying a direct contradiction is my reasoning ⁱⁿᶠ |
| 3. Helpers start without the rules | A helper has a fresh window. Explore and Plan load no CLAUDE.md. No helper gets memory notes or the output style. A project that excludes its CLAUDE.md drops it for the folder. | research:108-110; audit:9, audit:13-15, audit:22; research:125 | High for what loads ˢʳᶜ. Which loss causes which break is not measured ⁱⁿᶠ |
| 4. Long sessions | In 1,650 Claude Code sessions with one trivial annotation rule, compliance fell about 5.6 percent in odds per function generated. Conversation-only instructions can vanish at compaction. | research:117, research:111, research:116; asks:20 | The study is the only direct test. It covered one trivial rule on two models. Whether it holds for his rules is unknown (research:129, research:131) ⁱⁿᶠ |
| 5. Nothing gates a review | Drafts reach review with problems a program can find. 1,101 findings; per-review counts barely fall by round; 313 of 345 later-round findings repeat a kind already found. The rules and the known causes existed before almost every draft. | drafts-fail:7-9, drafts-fail:26-27, drafts-fail:57, drafts-fail:62 | Counts are computed ˢʳᶜ. Cause labels are helpers' reading (drafts-fail:20) ⁱⁿᶠ. Some findings may be reviewer noise: a reviewer asked for problems always finds some (research:114, research:120) ⁱⁿᶠ |
| 6. Judgment rules have no separate checker | Cases left out and meaning-of-a-line cannot be scripted. No code point ensures a semantic speech rule: one checker model caught 3 of 5 with 2 of 25 false alarms, the other caught 4 of 5 with 19 of 25 false alarms. The same agent often does and grades the work. | drafts-fail:13, drafts-fail:84; mods:175, mods:184; research:122; asks:28 | High that a script cannot do these ˢʳᶜ. Sample of 5 is too small for a rate (mods:175) |

Quotes that carry the root: Anthropic says "works most of the time, not every time" (research:37). Anthropic says "If something has to happen every time, make it a hook, a deny rule, or a managed setting." (research:36). Jackson: "You repeat the same mistakes every day because there's nothing enforcing you" (asks:18).

### B1b. Part A claims and where each is sourced

| Part A line | Source |
|---|---|
| Docs say nothing makes the model obey | research:100-102 |
| 129 of 131 have no program behind them | audit:113 |
| Helpers start nearly blank | research:109-110; audit:13-15 |
| Ten disagreements, some about gone things | audit:100; audit:93 |
| Breaks one whatever it does | my reasoning from audit:89-92 ⁱⁿᶠ |
| Longer session, less followed; one easy rule | research:117 |
| Draft program written today, nothing runs it | drafts-fail:11, drafts-fail:62 |
| No program can find some problems | drafts-fail:13, drafts-fail:84 |
| No source measures how often the fixes work | research:131 |

## B2. Fix for each cause

Label rule: ENFORCED only where code refuses or blocks. Code that delivers text is still a REMINDER, because the model decides whether to obey (research:100). Every ENFORCED row below depends on the probe in piece one confirming the mechanism; a probe that says no moves that row to REMINDER and the plan says so.

| Cause | Fix | Reaches | Label | Evidence for the mechanism |
|---|---|---|---|---|
| 1 | Helper launch refused unless model is Sonnet or Haiku and effort is set. Built and checked; runs only where the mod is loaded, so piece five installs it for every session | main agent and helpers, every project once installed | ENFORCED | spec1:5-9, spec1:21; check3:14, check3:62 |
| 1 | Review gate (B4) | every review launch | ENFORCED | audit:35, audit:40; mods:166 |
| 1 | Mechanical checks on a helper's report (banned phrases, wrong names, missing source marks), by a hook matched on the report call | helpers | ENFORCED for mechanical words only | mods:79, mods:157, mods:82 |
| 1 | Everything else in the short list stays a reminder, delivered by code at session start and after compaction | main agent | REMINDER | research:60; research:124 |
| 2 | Rule clean-up (B3): one short list, no direct contradictions, one home per rule, stale items archived. Only answered questions change a rule | all | REMINDER (it fixes the text; nothing enforces it) | audit:59-77, audit:89-98, audit:121-130 |
| 3 | Launch refused when the helper brief lacks the short-list block | every helper | ENFORCED for presence of the block; obedience REMINDER | mods:59; mods:156 |
| 3 | Same block prepended by code when a hook may rewrite the brief | every helper including Explore and Plan | REMINDER (code-delivered) | mods:156 |
| 3 | Named helper types preload a rules skill through the skills field | named types only | REMINDER | research:127, research:72 |
| 3 | Brief template: small scope, expected output, rules restated | helpers the main agent launches | REMINDER | research:125 |
| 4 | Work in small pieces; each helper is a fresh window | whole workflow | REMINDER | research:108-109, research:126 |
| 4 | Past a limit Jackson sets, refuse new edits and launches until a handoff file is saved; reads and messages to Jackson still pass. (mine: session limit) | main agent and helpers if hooks reach them | ENFORCED (refusal) | mods:59; audit:40 |
| 4 | Short list re-injected at startup and after compaction | main agent | REMINDER | research:60, research:124 |
| 5 | Pre-review gate runs the draft script and refuses the launch on any failure. Includes the stop-at-three counter | reviews in every project in the gate's scope. (mine: gate scope) | ENFORCED | script:519, script:602-603; B4 |
| 5 | Reviewer brief names the checklist, asks for blocking items first, and allows the answer none | reviewers | REMINDER | research:114; drafts-fail:10 |
| 6 | Different agent fills a coverage table and a rules-applied table before each draft; the gate refuses a draft whose tables are missing or have a blank cell. (mine: judgment tables) | drafts | ENFORCED for existence; truth of each cell REMINDER plus a separate check | drafts-fail:39, drafts-fail:42, drafts-fail:84 |

Not changed by this plan: the speech rules (walls of text, apologies, mistake reports). Their code points are mapped in mods:152, mods:184 and need their own plan. Out of scope here ⁱⁿᶠ.

Asks each cause addresses, by row in asks: cause 1 rows 2, 6, 13, 26, 27; cause 3 rows 13, 27; cause 4 row 8; cause 5 rows 4, 6, 7; cause 6 rows 1, 5, 14, 16 (asks:14, asks:18, asks:20, asks:28).

## B3. Fixing the rule set

Nothing here is decided. Each line becomes a question for Jackson; the question title is in brackets.

- Ten contradictions (audit:89-98): suggested defaults versus no guesses [suggested answers in questions]; fourth-response audit versus no mistake reports [auditing my own replies]; confidence rating versus no confidence guess [suggested answers in questions]; bigger helpers [bigger helper models]; old team and Rubrix lines versus the newer notes [lines about the old team and rubrix]; blocking checks versus the reach-you rule [blocking checks and the reach-you rule]; state a reading versus ask [stating a reading before asking]; questions section on every message versus short answers [the questions section at the end of every message]; the word check [the word check]; source marks versus no numbers and codes [source marks and the no-numbers rule].
- Hooks that back rules in no loaded file (audit:108-110) [checks that guard the old rules].
- Stale items (audit:121-130): pointers to files that do not exist, dangling memory links, the middle name in memory files, twelve backup copies of the settings file [old leftovers]. Two stale items are unestablished and are checked in piece four, not asked: the plan note that may still say web (audit:128) and where the larger skill list comes from (audit:130). One more is an older memory note that keeps a recommendation instruction with a later override appended; it is folded into [suggested answers in questions] (audit:127). The memory index repeats the description line of each of 35 files, and 11 memory notes say they are canon in the project rules file (audit:79); both go with the duplicates below.
- Duplicates (audit:59-77): 19 clusters. Proposed home for each: the global rules file reaches every project and every helper except Explore and Plan (audit:9, research:109), so it is the only place a rule reaches helpers. Memory notes and the voice file do not (audit:13-15). (mine: where each rule lives)
- Process rule: questions asked all at once, against the one-per-message note (audit:85) [many questions at once].

Method when answers arrive: write the short list from answered items only; each rule appears once, in his words where his words exist (asks holds them); each rule carries its label from B2; retired lines move to an archive file with a table old line to new home or retired (nothing is deleted). Re-run the audit commands (audit:134-146) and require zero direct contradictions and zero rules in two homes.

## B4. The review gate: where it is enforced

Goal: a review launch is refused until the draft script passes. The script already exits 1 on any failure and 2 when it cannot run (script:602-603, script:672-674).

Layers, strongest first:

- Layer A, user-level settings command hook on PreToolUse, matched to the Agent tool. Reads the launch input, finds the draft path, runs the wrapper from piece two, and exits 2 with the script's failure lines on stderr to refuse. Why first: a settings hook already blocks edits in this install (audit:35), settings hooks apply inside helpers (audit:40), and a settings command hook ran in the test where a user-tier mod's Stop hook was skipped (mods:166). Anthropic's docs say hooks run as shell commands regardless of what the model decides (research:57). (mine: change your settings)
- Layer B, the guard mod, a tool.call hook on the Agent tool. Same refusal. The model receives the refusal as an error result: "Refuses the call: the model receives the text as an error result." (mods:59). The pattern is already built for model and effort (spec1:5-9).
- Layer C, the agent.spawn hook, which fires for the Agent tool and for a workflow script's agent() launch (spec1:11). Covers the launch path A and B may miss, if its input carries the brief. Unknown ⁱⁿᶠ; probe in piece one.

How the hook knows it is a review launch: a required line DRAFT: followed by the path in every review brief. A launch whose description or brief says review, check or audit and has no such line is refused with a message asking for the line. Limit: words can be avoided, so a differently worded brief can pass. (mine: gate scope)

Fails closed: the wrapper turns any nonzero code, a crash, or a missing interpreter into exit 2. Anthropic's docs give exit code 2 as the code that blocks a stop (research:95). That exit 1 and exit 127 let a launch through is a likely reading ⁱⁿᶠ; piece one tests it.

Stays outside the gate: the main agent showing Jackson an unreviewed draft. Status UNCHECKED on the draft is the only mark (project:13).

## B5. Making helpers carry the rules

Evidence of what reaches a helper: fresh window; no conversation, no invoked skills (research:109); Explore and Plan load no CLAUDE.md (research:109); memory and output style do not load (research:110, audit:13-15). Anthropic says the main agent still has CLAUDE.md when it reads a helper's result, so most rules need not reach the helper, but a rule that must reach it is restated in the brief (research:125). Helper hooks from settings apply inside helpers (audit:40).

Routes, with labels in B2:

- Brief: a template the main agent fills (research:125). REMINDER.
- Hook, refuse: launch refused when the brief lacks the short-list block. ENFORCED for the block being present.
- Hook, rewrite: block prepended by a tool.call rewrite of the brief (mods:156). Whether the rewrite works on the Agent tool's brief is ⁱⁿᶠ; piece one tests it on a general helper and on Explore and Plan.
- Skill: a named helper type lists a rules skill in its skills field, so full content is injected (research:127). REMINDER. Works only for named types.
- Report check: a hook matched on the helper's final report call receives its message text (mods:79), and a SubagentStop block keeps the helper running with the reason as its next instruction (mods:82). ENFORCED for mechanical words only.

Keep the block short. Anthropic's docs say longer files reduce adherence (research:50, research:104); the one Claude Code test found no such effect (research:117). Treat length as unproven either way ⁱⁿᶠ.

## B6. Session length

- What is known: the study found compliance fell about 5.6 percent in odds per function generated, and found no effect of file size, position or contradictions (research:117). It used one trivial rule. Whether it describes Jackson's rules is not established (research:129, research:131) ⁱⁿᶠ.
- What follows: rule clean-up is supported by the docs (research:103-104) but not by that study. Session control is supported by the study. Both are in the plan; the plan does not claim either alone is the cause.
- Mechanisms, with labels: small pieces and fresh helper windows (research:108-109) REMINDER; state saved in files with a fresh start (research:126) REMINDER; short list re-injected after compaction (research:60) REMINDER; counter plus refusal after a limit Jackson picks, ENFORCED. A refusal leaves the agent able to message him, so it may not break the rule about reaching him; whether he reads it that way is the question [blocking checks and the reach-you rule] (audit:94) ⁱⁿᶠ.
- The limit and its unit are his to pick; no number is written here. (mine: session limit)
- Whether a hook receives a session id so a counter can be kept is ⁱⁿᶠ; probe in piece one.

## B7. Pre-mortem

- Fails open if a hook crashes, overruns or answers the wrong shape (mods:149). Guard: wrapper maps nonzero to exit 2; piece one tests exit 1 and a missing interpreter; piece three tests with the interpreter removed.
- Hooks fire when they should not and need upkeep: "Every hook and deny rule will occasionally fire when it shouldn't, and someone has to maintain each one." (research:96). Guard: the enforced set stays at four gates; each gate logs every fire so false fires can be counted in piece eight.
- Helper coverage unproven: blocking hooks may be skipped for helpers (mods:181-182). Guard: probe b; if it fails the helper-side rows become REMINDER and B2 is edited.
- The gate makes the draft format mandatory and recognizes reviews by words. Guard: the gate-scope answer; the refusal text names the failing check; bypass by wording is a stated limit.
- Clean-up deletes a rule he wanted. Guard: nothing changes without an answer; retired lines are archived, not deleted.
- Session limit fires mid-edit. Guard: refuse only new edits and launches; allow reads and messages; limit and unit are his.
- Reminders keep being ignored for judgment rules. Guard: piece seven; piece eight counts; no claim of a cure.
- Probe passes at project level but fails at user level. Guard: piece three repeats the key probes at user level before wiring.
- The plan itself was not vetted. Guard: status UNCHECKED; a separate agent checks it and leaves a receipt (project:13).

## B8. Build pieces, in order

Each piece is under five files. Each has acceptance and a check by a separate agent (project:13).

### Piece one. Probe the delivery paths

- Needs: Jackson's yes to throwaway tests (research:131, answer to throwaway tests and counts). Touches none of his files.
- Does: in a throwaway folder inside the workspace, with a project-level settings file and a small mod, answer eight yes or no questions with a saved log each: (a) a PreToolUse command hook matched to Agent fires on a launch and exit 2 refuses it with the text reaching the model, while exit 1 and a missing program let it through; (b) the same hook fires for a launch made inside a helper and for a workflow-script launch; (c) a tool.call rewrite of the brief reaches the helper, including Explore and Plan; (d) SessionStart text reaches the model at startup and after a real compaction; (e) a hook matched on the helper's report call fires and its exit-2 reason returns to the helper; (f) a user-tier mod loads in an ordinary session, and how (spec1:21 says the dev mod loads only where started with a plugin flag); (g) user-level settings hooks apply in a different project folder; (h) the hook input carries a session id.
- Criteria met: refused before review depends on a, b, e; helpers carry the list depends on c; long sessions stop cleanly depends on h; fails closed depends on a.
- Acceptance: each of a to h has yes, no or unclear, a log file and the command that made it; the global settings file and both CLAUDE.md files hash the same before and after.
- Check (separate agent): re-run two probes from the logs, one refusal and one pass-through, and compare the hashes.
- Effect: any no moves that fix from ENFORCED to REMINDER in B2.

### Piece two. Make the script a safe gate

- Needs: nothing from Jackson. Files: the script (edit), a new wrapper script in the tools folder, its test.
- Does: (a) a new check that fails when the core citation checks looked at nothing, closing the hollow pass where a draft with no citations exits 0 with the checks printed NOT RUN (script:585, script:602-603); (b) a wrapper that runs the script under python3 -I and turns any nonzero code, crash or missing interpreter into exit 2, printing only the failing lines and the result line; (c) selftest cases for the new check.
- Criteria met: fails closed; labels are true.
- Acceptance: selftest passes with the new case; the wrapper returns 2 for a failing draft, a missing file and an empty PATH, and 0 for a clean draft; results on three existing drafts of different kinds are listed in a note.
- Check (separate agent): delete the new check and the selftest must fail; make the wrapper return 1 and its test must fail.

### Decision point

Jackson answers the questions at the end of this file. Nothing below is designed until he does.

### Pieces that wait on his answers (one line each, not designed)

- Piece three. Wire the review gate in the user settings, then repeat the key probes at user level. Needs answers to: change your settings, gate scope, when a checker fails. Needs piece one results.
- Piece four. Rule clean-up: apply the answers, write the one short list, archive retired lines, re-run the audit commands. Criteria met: rules agree; nothing decided for him. Needs answers to: suggested answers in questions, auditing my own replies, bigger helper models, lines about the old team and rubrix, checks that guard the old rules, blocking checks and the reach-you rule, the questions section at the end of every message, the word check, source marks and the no-numbers rule, stating a reading before asking, old leftovers, where each rule lives, many questions at once.
- Piece five. Helpers launch right and carry the list: install the model-and-effort guard for every session, refuse or rewrite briefs, brief template, report check. Needs answers to: change your settings, when a checker fails. Needs piece one and piece four. Split further when designed.
- Piece six. Session length: counter, handoff file, refusal after the limit, startup and compaction re-injection. Needs answers to: session limit, change your settings. Needs piece one and piece four.
- Piece seven. Judgment tables: coverage table and rules-applied table filled by a different agent; the gate checks they exist. Needs answers to: judgment tables. Needs piece three.
- Piece eight. Measure: re-run the correction count over new sessions, count gate fires and false fires, compare with the baseline of 704 corrections over 16 days (asks:9). Needs answers to: throwaway tests and counts.

## B9. Success criteria

- **Refused before review.** A draft that fails the script cannot start a review in any project inside the gate's scope.
- **Helpers carry the list.** Every helper launch includes the short list or is refused.
- **Rules agree.** The always-loaded rules have no direct contradiction and each rule has one home.
- **Fails closed.** A crash, a timeout or a missing interpreter blocks or says so; it never passes silently.
- **Labels are true.** Each ENFORCED row has a test that shows the refusal; each REMINDER row claims nothing more.
- **Long sessions stop cleanly.** After the limit Jackson picks, edits and launches refuse until a handoff is saved, and messages to Jackson still work.
- **Nothing decided for him.** Every change to one of his rules traces to an answer.
- **Measured.** Corrections per day are counted before and after, with the method of asks:9.

## B10. Facts outside the seven files

Each is ⁱⁿᶠ and each becomes a probe in piece one. Fix for all: run the probe, record yes or no.

- A settings hook can match the Agent tool by name. ⁱⁿᶠ
- Exit 2 refuses a launch from a settings hook, and exit 1 or 127 lets it through. ⁱⁿᶠ Stop-hook evidence only (research:95).
- A user-level settings file applies in every project folder. ⁱⁿᶠ
- A tool.call rewrite works on the Agent tool's brief. ⁱⁿᶠ Generic rewrite is documented (mods:156).
- A user-tier mod can be installed so it loads in ordinary sessions. ⁱⁿᶠ A user-tier mod exists (mods:166); the dev location loads only by flag (spec1:21).
- The agent.spawn event carries the brief. ⁱⁿᶠ
- Hook input carries a session id. ⁱⁿᶠ

## B11. Assumptions and boundaries

- Assumes: the mechanisms in B10 exist as guessed. Correct me now or piece one finds out.
- Always: label each fix; cite; run the script on each version; a separate agent checks and leaves a receipt in the checks folder.
- Ask first: any settings or rules edit; any deletion; any Opus helper; any test.
- Never: decide a rule change for him; delete a retired rule (archive it); claim a fix works before it is measured.

# OPEN FOR JACKSON. Questions for Jackson

All of these can be answered in any order. Nothing waits on another. Answer only the ones you want to. Anything unanswered stays as it is today.

**Suggested answers in questions.** One of your notes says every question should come with short answer choices and a suggested default. Another says no guess, no pick and no recommendation unless it is a sourced fact. Your voice file also says to give a confidence level, which the second note rules out. One older note keeps the recommendation instruction with the newer override added below it. An agent cannot follow both. Which stands: suggested defaults allowed, never allowed, or allowed only when sourced? Does the confidence rule stay or go?
Needed before the rule clean-up.

**Auditing my own replies.** Your voice file says every fourth response, audit recent responses against the rules and report violations, and show how you will fix mistakes. A newer note says never report mistakes: fix them and show only results. Which stands: report them, fix silently, or audit only when you ask?
Needed before the rule clean-up.

**Bigger helper models.** One note says use a model bigger than Sonnet only after asking you and getting a yes. Another allows the biggest model for adversarial checks where a wrong verdict costs you, with no asking step. Which stands?
Needed before the rule clean-up.

**Lines about the old team and rubrix.** Your global rules file still names a team lead as the final word on the old team's code, and points nine times to a Rubrix rules file. Two notes say that team is gone, Rubrix is replaced, and no rules are to be built on or moved from it. Remove those lines from the always-loaded file, keep them, or keep only some?
Needed before the rule clean-up.

**Checks that guard the old rules.** Four of your installed checks belong to Rubrix: three at the end of a reply and one before edits to the old team's repo. Two ban certain words or demand plans for that repo. Another only fires when a reply contains a label that no loaded file asks for. For each: remove, keep, or leave until the new rule list is written?
Needed before the rule clean-up.

**Blocking checks and the reach-you rule.** One of your rules says never design a check that stops the agent from reaching you. Several installed checks, and the ones in this plan, do refuse a reply or a launch. In this plan a refusal always tells the agent what to fix, and the agent can always still message you. Does that satisfy the rule as you meant it, should the rule be reworded, or should blocking be dropped?
Needed before the rule clean-up.

**The questions section at the end of every message.** One note says end every message with a section called Questions for you, even when it only says there are none. Other notes say use the fewest words and no filler. Keep it on every message, only when you have something to ask, or never?
Needed before the rule clean-up.

**The word check.** Your project file sends the word check to the teaching skill in one place, and says check means an independent audit with a receipt in another. When you say check, which should run, or both?
Needed before the rule clean-up.

**Source marks and the no-numbers rule.** Your rules ask for the small raised marks that show whether a claim was read this session or is a guess. A note says you do not speak in numerals and codes. Do the marks count as codes? Should replies to you keep them, keep them only in saved files, or drop them?
Needed before the rule clean-up.

**Stating a reading before asking.** Your global file says to state your reading of an unclear task in one sentence before choosing. Another note says that offering several guesses is no substitute for asking. Which stands: state one reading and then ask, ask only, or something else?
Needed before the rule clean-up.

**Old leftovers.** Four small clean-ups. Say yes or no to each. First: fix two pointers to files that do not exist, a glossary file and a decision-records folder. Second: fix two memory links that point at nothing. Third: move twelve old backup copies of your settings file into an archive folder. Fourth: replace your middle name with Jackson in memory files and the memory index, as your naming rule says for living files. Nothing is deleted.
Needed before the rule clean-up.

**Where each rule lives.** The same rule often sits in up to three places. Your global rules file reaches helpers, but memory notes and your voice file do not. The plan would keep one short list in the global rules file, keep memory notes as history with no rule living only there, and keep only voice rules in the voice file. Is that the home you want, or name another? (mine: where each rule lives)
Needed before the rule clean-up.

**Many questions at once.** Your notes say one question for each reply. This request asked for all independent questions together. For future plans: all independent questions together, one for each reply, or you say each time?
Needed before the rule clean-up.

**Change your settings.** The fixes mean adding checks to your global settings file and a short rule list to your global rules file. May I make those edits, each one shown to you first, or none until you say yes for each piece? (mine: change your settings)
Needed before the gate wiring.

**Throwaway tests and counts.** Two separate yes or no answers. First: may small tests run in a throwaway folder that touches none of your files? Second: may I re-run the count of your corrections over your chat records, to see whether things improve?
Needed before the first build piece.

**Gate scope.** The plan would refuse to start a review until the draft check passes. Three choices. First: which files count as drafts: every draft in every project, only files marked as drafts, or only this project. Second: how a review is recognized: a required draft line in every review brief, the words review, check or audit, or both. The program can only go by words or by that line, so a differently worded brief can slip past. Third: does the stop-at-three rule also apply to records such as the ledger? The draft check expects one format: a part for you, a part for the builder, a sources list and a questions part. (mine: gate scope)
Needed before the gate wiring.

**Session limit.** In the only test on Claude Code itself, the count of functions the agent had written in a session predicted whether a rule was followed. The plan can count what the agent does and, past a limit you set, refuse new file edits and helper launches until a handoff note is saved. Messages to you would still go through. What should count as the limit: number of actions, number of files written, elapsed time, or only your say-so? What size? Or should nothing be refused and the agent only told? (mine: session limit)
Needed before the session-length piece.

**When a checker fails.** If a checker program crashes, runs out of time or cannot run, it can block the action and tell you, let it through and tell you, or let it through silently. Which one, and does it differ by checker? (mine: when a checker fails)
Needed before the gate wiring.

**Judgment tables.** Two things no program can check are whether a case was left out and whether your rules were applied. The plan has a different agent fill two tables before each draft: every item the draft must cover, and every rule that applies with where the draft follows it. This adds one helper run per draft. Keep it, drop it, or use it only for some kinds of draft? (mine: judgment tables)
Needed before the judgment-table piece.

## Pre-draft check output (run before this paste; the checksum of the file now differs)

```
predraft_check.py  2026-11-04 20:59:33
draft: /Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04.md (305 lines, sha256 f7e75a7cbe37ca56)

id   check                                                 FAIL  WARN  PASS  looked
P1   cited absolute paths exist                               0     0     9       9
P2   cited file:line exists and is not blank                  0     0   155     155
P3   quoted words are at the cited line                       0     0     5       5
P4   no quote shortened with an ellipsis                   NOT RUN (found nothing to check; a check that looked at nothing is not a pass)
P5   ˢʳᶜ mark has a locator                                   0     0     0       0
P6   absence claims show the search                        NOT RUN (found nothing to check; a check that looked at nothing is not a pass)
M1   every (mine) tag has an Open question                    0     0     0      13
M2   every Open question says what it blocks                  0     0     0      19
M3   Open questions are independent                           0     0     0      19
M4   chosen limits carry a source or (mine)                NOT RUN (found nothing to check; a check that looked at nothing is not a pass)
X1   section references resolve                               0     0     0      22
X2   fail-rule references resolve                          NOT RUN (found nothing to check; a check that looked at nothing is not a pass)
X3   question names resolve                                   0     0     0      22
X4   every receipt finding has a row                       NOT RUN (found nothing to check; a check that looked at nothing is not a pass)
X5   criteria are used and defined                            0     0     0       8
C1   no codes in Jackson parts                                0     0     0     104
C2   no banned words in Jackson parts                         0     0     0     104
C3   no file:line, backticks or numerals in Jackson parts     0     0     0     104
R1   draft number within 3                                    0     0     0       0
R2   status and receipt                                       0     0     0       1
E1   cited lists echoed (hint only)                           0     0     0      19

TOTAL: 0 FAIL, 0 WARN

[INFO] P5 line 7: Part A carries 5 ˢʳᶜ marks; their locators must be in B1 (7 rows). Script cannot match them one to one.
[INFO] M1 line 0: (mine) tags by question: change your settings=2, gate scope=3, judgment tables=2, session limit=3, when a checker fails=1, where each rule lives=2
[INFO] R1 line 1: title says version 1; 0 receipt(s) in checks/ name this draft: none
[INFO] R2 line 3: status UNCHECKED (correct while no separate agent has checked this version)
[INFO] E1 line 70: cites audit:108-110, which holds 3 list items; 1 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 71: cites audit:121-130, which holds 10 list items; 10 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 72: cites audit:13-15, which holds 3 list items; 2 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 85: cites audit:13-15, which holds 3 list items; 3 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 87: cites audit:89-92, which holds 4 list items; 4 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 99: cites spec1:5-9, which holds 4 list items; 2 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 103: cites audit:89-98, which holds 10 list items; 9 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 103: cites audit:121-130, which holds 10 list items; 10 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 123: cites audit:89-98, which holds 10 list items; 7 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 124: cites audit:108-110, which holds 3 list items; 3 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 125: cites audit:121-130, which holds 10 list items; 4 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 126: cites audit:13-15, which holds 3 list items; 2 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 138: cites spec1:5-9, which holds 4 list items; 3 show no word echoed on this line (check nothing was left out)
[INFO] E1 line 149: cites audit:13-15, which holds 3 list items; 1 show no word echoed on this line (check nothing was left out)

RESULT: no scriptable FAIL; WARN items still need a reader
```
