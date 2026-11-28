# Anthropic official guidance for long, multi-step Claude Code work

Date of research: 2026-11-10. Record with proof (script check PASS): /Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-10-what-does-anthropic-official-guidance-sa/record.md
Raw saved pages (copies of the exact files the record checks): /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/sources/ (s1 to s31; sources.json maps each to its web address; test-1.txt is a local line count).

## Disclosures first
- The jx-research skill steps were followed except: the independent checker it names (armoury-reviewer) is not in this session's agent list, so no separate agent re-checked this. The Thorough plan was written after the first searches. No helper agents were used. The isolated red-team tool was not run; my own attack is at the bottom of record.md.
- Pages saved but not used for any quote: S6 (same file as S5), S10 (same page as S2), S12, S30. Saved but not read in full: S15, S16, S18, S19. S25 (claude.com/blog) is outside your official list and is not relied on (C49 says so). S26 sits at anthropic.com/research, labelled Team Engineering, and is marked no longer maintained; it is used only as the old-advice side of the emphasis comparison.
- The script check proves each quote is word for word in its saved page. It does not prove a quote supports a claim; claim sentences are my plain-words summaries, so read each quote under its claim.
- Docs pages on code.claude.com and platform.claude.com show no last-updated date in the fetched text (fetched 2026-11-10). Engineering-post dates are in C48.
- Label key: ˢʳᶜ = word-for-word quote saved and checked, claim ids given. ⁱⁿᶠ = my reasoning combining several claims.

## Short answer (plain words)
1. Following all standing instructions. CLAUDE.md and memory are only context the model tries to follow, not enforced (C1)ˢʳᶜ. Keep each file under about 200 lines, specific, and free of contradictions (C2, C3)ˢʳᶜ. A rule with no exceptions belongs in a hook, which the harness runs every time (C6, C7)ˢʳᶜ. Piling on emphasis is no longer advised (C5)ˢʳᶜ. Old cautions in notes and rules can hold the model back (C12)ˢʳᶜ. Helpers may not receive your rules unless you restate them (C40, C52)ˢʳᶜ/ⁱⁿᶠ (C52 is my reading of the docs).
2. Not calling work finished early. Anthropic names the failure: agents declare victory, mark features done untested, end turns with work still owed (C15, C23)ˢʳᶜ. Fixes: give a real check and ask for its output (C26)ˢʳᶜ; keep a checklist (C30)ˢʳᶜ; use a Stop hook or /goal so something outside the agent decides when it is done (C9, C27)ˢʳᶜ; treat a text-only end of turn as a report (C22)ˢʳᶜ; audit progress claims against tool results (C25)ˢʳᶜ.
3. State across a long session and a restart. Keep progress notes, a structured test or feature list, and git commits; start the next session by reading them (C16, C17, C18)ˢʳᶜ. Instructions said only in chat can be lost at compaction, root CLAUDE.md is re-read from disk (C10, C11)ˢʳᶜ. The prompting guide says to consider a brand-new context rather than compaction, and the harness post says compaction alone was not sufficient (C19)ˢʳᶜ. Whether a fresh start beats compaction for Jackson's setup is ⁱⁿᶠ.
4. Subagents and reviewers. Subagents suit noisy side work and independent review, cost tokens, and start with no memory of the chat (C39 to C41)ˢʳᶜ. A fresh-context reviewer helps (C32, C35)ˢʳᶜ, but official pages differ by model on asking for verifier subagents or holding them back (C34, C36, C45): Fable 5 recommends them (C34)ˢʳᶜ; Opus 5 and Sonnet 5.5 say to remove or hold them back (C36)ˢʳᶜ; the combined picture is ⁱⁿᶠ (C45) and the choice is the person's.
Counter-sources (more is not always better): C5, C12, C13, C14, C21, C31, C36, C37, C41, C43. No official page gives a best number of review rounds (C50).

## Claims, each with its exact quotes and source address

### C1 (FACT)
Anthropic says CLAUDE.md and memory files are only context that Claude reads and tries to follow; they are not enforced, there is no guarantee of strict compliance, and even strong wording leaves each turn up to Claude.

- Q1 [S1] https://code.claude.com/docs/en/memory.md
  "Claude treats them as context, not enforced configuration."
- Q6 [S1] https://code.claude.com/docs/en/memory.md
  "there's no guarantee of strict compliance, especially for vague or conflicting instructions."
- Q12 [S2] https://code.claude.com/docs/en/best-practices.md
  "no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call."

### C2 (FACT)
Size guidance is stated: aim under 200 lines per CLAUDE.md file because longer files use more context and lower how well rules are followed; splitting into imported files does not cut that cost; and every line takes some of Claude's attention on every task.

- Q3 [S1] https://code.claude.com/docs/en/memory.md
  "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Q4 [S1] https://code.claude.com/docs/en/memory.md
  "help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them."
- Q15 [S2] https://code.claude.com/docs/en/best-practices.md
  "every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not."

### C3 (FACT)
Writing guidance: make each instruction concrete enough to check, keep them specific and short, and remove contradictions because Claude may pick one of two conflicting rules arbitrarily.

- Q10 [S1] https://code.claude.com/docs/en/memory.md
  "Write instructions that are concrete enough to verify"
- Q2 [S1] https://code.claude.com/docs/en/memory.md
  "The more specific and concise your instructions, the more consistently Claude follows them."
- Q5 [S1] https://code.claude.com/docs/en/memory.md
  "if two instructions contradict each other, Claude may pick one arbitrarily."
- Q6 [S1] https://code.claude.com/docs/en/memory.md
  "there's no guarantee of strict compliance, especially for vague or conflicting instructions."

### C4 (FACT)
The docs say to cut what Claude can work out from the code itself (folder layouts, dependency lists, architecture overviews) and keep pitfalls, reasons and conventions that differ from tool defaults.

- Q9 [S1] https://code.claude.com/docs/en/memory.md
  "it cuts content Claude can derive from the codebase, such as directory layouts, dependency lists, and architecture overviews, and keeps pitfalls, rationale, and conventions that differ from tool defaults."

### C5 (FACT)
Emphasis changed: the 2025 blog said Anthropic tuned lines with IMPORTANT or YOU MUST, but that post (at anthropic.com/research, labelled Team Engineering) is marked no longer maintained, and the current docs say adding IMPORTANT probably will not fix a missed line and that piling on emphasis mostly makes Claude over-apply the rule.

- Q127 [S26] https://www.anthropic.com/research/claude-code-best-practices
  "often tune instructions (e.g. adding emphasis with "IMPORTANT" or "YOU MUST") to improve adherence."
- Q126 [S26] https://www.anthropic.com/research/claude-code-best-practices
  "This blog post is no longer maintained. For the most current Claude Code best practices, please refer to the official documentation"
- Q14 [S2] https://code.claude.com/docs/en/best-practices.md
  "adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions"
- Q22 [S2] https://code.claude.com/docs/en/best-practices.md
  "Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule."

### C6 (FACT)
The current docs' stated fix for a line Claude keeps missing: either the file is too long and the line is getting lost (shorten the file), or it is a no-exceptions rule that belongs in a hook.

- Q14 [S2] https://code.claude.com/docs/en/best-practices.md
  "adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions"
- Q13 [S2] https://code.claude.com/docs/en/best-practices.md
  "line and Claude still misses it, that's a sign the line belongs in a hook."

### C7 (FACT)
Hooks are Anthropic's stated way to make a rule hold every time: the hooks guide says certain actions always happen rather than relying on the model to choose to run them, and the best-practices page says anything that must happen every time should be a hook, deny rule or managed setting.

- Q36 [S3] https://code.claude.com/docs/en/hooks-guide.md
  "which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them."
- Q11 [S2] https://code.claude.com/docs/en/best-practices.md
  "Claude Code applies this every time, no matter what the model decided to do."
- Q16 [S2] https://code.claude.com/docs/en/best-practices.md
  "If something has to happen every time, make it a hook, a deny rule, or a managed setting."
- Q7 [S1] https://code.claude.com/docs/en/memory.md
  "Hooks execute as shell commands at fixed lifecycle events and apply regardless of what Claude decides to do."

### C8 (FACT)
Limits on hooks: prompt-type and agent-type hooks ask another model to decide so they are not deterministic, and the docs advise keeping the enforced set small because every hook and deny rule will sometimes fire when it should not.

- Q148 [S2] https://code.claude.com/docs/en/best-practices.md
  "asks *another model* to decide, so it isn't deterministic either."
- Q25 [S2] https://code.claude.com/docs/en/best-practices.md
  "Whatever the scope, keep the enforced set small. Every hook and deny rule will occasionally fire when it shouldn't"

### C9 (FACT)
A Stop hook runs when Claude tries to end its turn and can send it back to work (exit code 2), but Claude Code overrides it after eight blocks in a row with no tool call between, and Stop hooks fire whenever Claude finishes responding, not only at task completion.

- Q21 [S2] https://code.claude.com/docs/en/best-practices.md
  "runs your script whenever Claude tries to end its turn, and sends Claude back to work if the script exits with code 2."
- Q38 [S3] https://code.claude.com/docs/en/hooks-guide.md
  "Claude Code overrides a Stop hook after it blocks eight times in a row with no tool call from Claude in between."
- Q39 [S3] https://code.claude.com/docs/en/hooks-guide.md
  "hooks fire whenever Claude finishes responding, not only at task completion."

### C10 (FACT)
After compaction, instructions given only in the conversation can be lost; the fix stated is to put persistent rules in CLAUDE.md, and the hooks guide offers a SessionStart hook to re-inject key context after compaction.

- Q32 [S7] https://code.claude.com/docs/en/how-claude-code-works.md
  "As you work, context fills up. Claude compacts automatically, but instructions from early in the conversation can get lost."
- Q33 [S7] https://code.claude.com/docs/en/how-claude-code-works.md
  "The summary keeps your requests and key code snippets, but detailed instructions from early in the conversation may be lost."
- Q8 [S1] https://code.claude.com/docs/en/memory.md
  "Add conversation-only instructions to CLAUDE.md to make them persist."
- Q37 [S3] https://code.claude.com/docs/en/hooks-guide.md
  "When Claude's context window fills up, compaction summarizes the conversation to free space. This can lose important details."
- Q150 [S3] https://code.claude.com/docs/en/hooks-guide.md
  "to re-inject critical context after every compaction."

### C11 (FACT)
What survives compaction depends on how a rule was loaded: path-scoped rules and nested CLAUDE.md files are summarized away with the rest of the conversation, and long skill files are cut from the end, so the most important lines should go at the top.

- Q34 [S13] https://code.claude.com/docs/en/context-window.md
  "Path-scoped rules and nested CLAUDE.md files load into message history when Claude reads, writes, or edits their trigger file, so compaction summarizes them away with everything else."
- Q35 [S13] https://code.claude.com/docs/en/context-window.md
  "Truncation keeps the start of the file, so put the most important instructions near the top of"

### C12 (FACT)
Counter-source on too many rules: Anthropic's Fable 5.2 page says cautions pile up in memory, notes, instruction files and messages between agents; the model follows them closely and in their test one old 'never retry' note changed behavior from nearly always retrying to retrying about four times in ten; the fix is to delete cautions whose reason is gone and write each absolute rule with its scope and reason.

- Q65 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "Cautious instructions build up wherever context carries over: memory, notes, instruction files, and messages between agents."
- Q66 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "Memory files, notes, and instruction files collect cautions over time, and the model might have written some of them itself."
- Q67 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "rewrite absolute rules so that they state their scope and reason."
- Q68 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "With those notes in context, and with nothing in the prompt that allowed retries, the model retried after a tool was busy in about four in ten tries, down from nearly all without those notes."

### C13 (FACT)
More instructions can make things worse: Anthropic says older prescriptive skills can lower output quality on Fable 5, that Claude 4.6 models can over-react to anti-laziness lines written for older models, and that hard-coded complex prompt logic is fragile.

- Q85 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality."
- Q55 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Claude 4.6 models are more proactive and might overtrigger on instructions that were needed for previous models."
- Q118 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "engineers hardcoding complex, brittle logic in their prompts to elicit exact agentic behavior. This approach creates fragility and increases maintenance complexity over time."

### C14 (FACT)
Counter-source on over-prompting: the best-practices page says a plain first prompt in a fresh session usually already does the right thing, and that telling Claude to keep going or not be lazy is more likely to cause over-work than fix a stall.

- Q149 [S2] https://code.claude.com/docs/en/best-practices.md
  "Claude Code is built in a way that, in most cases, your first plain prompt in a fresh session already does the right thing"
- Q23 [S2] https://code.claude.com/docs/en/best-practices.md
  "Current models usually carry on through an agreed task without being told, and lines like that are more likely to cause over-work than fix a stall."

### C15 (FACT)
Anthropic's long-running-agent post names the failure: a later agent looks around, sees progress and declares the job done; it also lists declaring victory too early and marking features done prematurely, and marking a feature complete without proper end-to-end testing.

- Q91 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "After some features had already been built, a later agent instance would look around, see that progress had been made, and declare the job done."
- Q92 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "Claude declares victory on the entire project too early."
- Q93 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "Claude marks features as done prematurely."
- Q94 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "One final major failure mode that we observed was Claude’s tendency to mark a feature as complete without proper testing."

### C16 (FACT)
Anthropic's fix there: a structured feature list file (JSON, because the model is less likely to overwrite it than Markdown) with every feature starting as failing, one feature at a time, and real browser-testing tools, which dramatically improved results.

- Q100 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files."
- Q101 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "the next iteration of the coding agent was then asked to work on only one feature at a time."
- Q95 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "Providing Claude with these kinds of testing tools dramatically improved performance"

### C17 (FACT)
State across sessions and restarts: keep a progress notes file plus git history so a fresh session can learn the state, commit with descriptive messages at the end of each piece, and have the next session start by reading the progress file, test list and git log.

- Q98 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "The key insight here was finding a way for agents to quickly understand the state of work when starting with a fresh context window, which is accomplished with the claude-progress.txt file alongside the git history."
- Q99 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "we found that the best way to elicit this behavior was to ask the model to commit its progress to git with descriptive commit messages and to write summaries of its progress in a progress file."
- Q52 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Git provides a log of what’s been done and checkpoints that can be restored."
- Q59 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Review progress.txt, tests.json, and the git logs."

### C18 (FACT)
The prompting best-practices page says to set up a framework in the first context window (tests, setup scripts), track tests in a structured file, emphasize incremental progress, and give Claude tools to verify its own work as tasks get long.

- Q48 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Claude maintains orientation across extended sessions by focusing on incremental progress, making steady advances on a few things at a time rather than attempting everything at once."
- Q50 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Ask Claude to create tests before starting work and keep track of them in a structured format"
- Q53 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "As the length of autonomous tasks grows, Claude needs to verify correctness without continuous human feedback."

### C19 (FACT)
On restart versus compaction: the prompting guide says consider a brand new context window over compaction because the model discovers state from the file system, and the harness post says compaction alone was not sufficient and does not always pass clear instructions to the next agent.

- Q60 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "consider starting with a brand new context window rather than using compaction."
- Q97 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "However, compaction isn’t sufficient."
- Q96 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "This happens even with compaction, which doesn’t always pass perfectly clear instructions to the next agent."

### C20 (FACT)
Context rot is an official term: as the number of tokens grows the model recalls less accurately, so Anthropic says to keep the smallest set of high-signal tokens; the harness-design post adds 'context anxiety', where some models wrap up work early as they near what they believe is their limit.

- Q114 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "as the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases."
- Q120 [S17] https://platform.claude.com/docs/en/build-with-claude/context-windows.md
  "As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
- Q110 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "in which they begin wrapping up work prematurely as they approach what they believe is their context limit."
- Q115 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."

### C21 (FACT)
Counter-source: the current best-practices page lists 'manage the context window aggressively' as old advice, saying running out is rare now, though clearing between tasks is still worth doing.

- Q140 [S2] https://code.claude.com/docs/en/best-practices.md
  "Most current models have a 1M-token window and compaction happens on its own, so running out is rare."

### C22 (FACT)
Fix for stopping early on Opus 5.5: treat a text-only end of turn as a report, not proof of completion; keep parts in a checklist; send a message naming open items; optionally have a separate smaller model check a stated completion condition each turn; stop after two or three automatic continuations; and do not treat the task as done while a background command or subagent is running.

- Q87 [S31] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
  "Treat a text-only end of turn as a report rather than as proof the task is done. Keep the task’s parts in a checklist the model updates, such as a to-do tool or a file."
- Q88 [S31] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
  "You can also state the completion condition up front and have a separate, smaller model check the conversation against it at each end of turn"
- Q89 [S31] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
  "stop after two or three automatic continuations on the same task rather than repeating them indefinitely, so that a run that is genuinely stuck ends and can be reviewed."
- Q90 [S31] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
  "If something the model started is still running, such as a background command or a subagent, don’t treat the task as done yet"

### C23 (FACT)
Fable 5.2 page: on long multistep tasks it sometimes ends a turn before the work is done; Anthropic's suggested system-prompt text halved sessions ending with doable work left, did not remove endings that list what remains and stop, and raised output tokens by about 30 percent.

- Q62 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "On long, multistep tasks, Claude Fable 5.2 sometimes ends a turn before the work is done."
- Q63 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "With a version of this text, about half as many sessions ended with doable work left."
- Q64 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "The text removed most endings that ask permission or offer to continue, but not endings that list what remains and then stop."
- Q142 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "Output tokens rose by about 30 percent."

### C24 (FACT)
Sonnet 5.5 page (the model running this research): at lower effort it can check in early or report a change done without running a check; Anthropic gives prompt text for both, and says the keep-working text makes sessions run longer and cost more.

- Q71 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "the model sometimes checks in before the work is done. It might pause to confirm a plan, ask a question it could answer itself, or stop after one part of a multipart task to ask whether to continue."
- Q72 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "Keep working until everything the user asked for is done, and only stop to ask when you can't go on without the user or before a risky step."
- Q141 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "so sessions at those levels run longer and cost more."
- Q76 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "it sometimes reports a change as done without running a check that exercises it."
- Q77 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "run a real check that exercises the change before reporting it done"

### C25 (FACT)
Fable 5 page: asking the model to audit each progress claim against a tool result from this session nearly eliminated fabricated status reports in Anthropic's testing.

- Q84 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "Before reporting progress, audit each claim against a tool result from this session."
- Q83 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "In Anthropic’s testing, this nearly eliminated fabricated status reports even on tasks designed to elicit them:"

### C26 (FACT)
For correctness evidence, the docs say to ask for the command and its output (a bare 'all tests pass' tells you little), the /goal feature matters for long background runs where Claude sometimes ends a turn with items still open, and the compiler post says the checker must be nearly perfect or Claude solves the wrong problem.

- Q17 [S2] https://code.claude.com/docs/en/best-practices.md
  "on its own tells you very little, and reading the output is faster than rerunning the check yourself."
- Q20 [S2] https://code.claude.com/docs/en/best-practices.md
  "where Claude sometimes ends a turn with a progress summary while items are still open, and the goal sends it back."
- Q131 [S27] https://www.anthropic.com/engineering/building-c-compiler
  "So it’s important that the task verifier is nearly perfect, otherwise Claude will solve the wrong problem."

### C27 (FACT)
The /goal command lets a separate evaluator model decide completion after each turn, but that evaluator only reads what Claude has shown in the conversation, and a turn or time limit can be written into the condition.

- Q45 [S14] https://code.claude.com/docs/en/goal.md
  "completion is decided by a fresh model rather than the one doing the work."
- Q46 [S14] https://code.claude.com/docs/en/goal.md
  "It doesn't run commands or read files independently, so write the condition as something Claude's own output can demonstrate."
- Q47 [S14] https://code.claude.com/docs/en/goal.md
  "To bound how long a goal runs, include a turn or time clause in the condition"

### C28 (FACT)
The agent-team post says an ordinary Claude Code session on a long problem may solve part and then stop and wait for input, which is why that author used a loop.

- Q132 [S27] https://www.anthropic.com/engineering/building-c-compiler
  "the model may solve part of it, but eventually it will stop and wait for continued input"

### C29 (FACT)
Plan-then-act: plan mode researches and proposes without editing until you approve; the docs suggest writing a SPEC.md and building from it in a fresh session; the 2025 post suggested saving the plan to a document or issue to reset to; Anthropic's harness post found that without a planner the generator under-scoped, and had builder and checker agree on what done looks like before coding.

- Q135 [S28] https://code.claude.com/docs/en/permission-modes.md
  "Plan mode tells Claude to research and propose changes without making them."
- Q30 [S2] https://code.claude.com/docs/en/best-practices.md
  "start a fresh session to build from it, so the build begins with a clean context and a written definition of done."
- Q143 [S26] https://www.anthropic.com/research/claude-code-best-practices
  "you can have Claude create a document or a GitHub issue with its plan so that you can reset to this spot"
- Q144 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "Without the planner, the generator under-scoped"
- Q111 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "The generator proposed what it would build and how success would be verified, and the evaluator reviewed that proposal to make sure the generator was building the right thing."

### C30 (FACT)
Checklists and notes: Anthropic recommends a Markdown file or issue as a checklist for large multi-step jobs (fix and verify each item before checking it off), a to-do list or NOTES file for progress across many tool calls, and a checklist the model updates in unattended runs.

- Q128 [S26] https://www.anthropic.com/research/claude-code-best-practices
  "improve performance by having Claude use a Markdown file (or even a GitHub issue!) as a checklist and working scratchpad"
- Q116 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "this simple pattern allows the agent to track progress across complex tasks"
- Q87 [S31] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5.md
  "Treat a text-only end of turn as a report rather than as proof the task is done. Keep the task’s parts in a checklist the model updates, such as a to-do tool or a file."

### C31 (FACT)
Counter-source: the tools reference says the task-list tools are off by default on newer models because those models keep track of multi-step work without a written checklist and the tool text takes up context.

- Q134 [S29] https://code.claude.com/docs/en/tools-reference.md
  "On newer models, Claude keeps track of multi-step work without a written checklist, and the tools' definitions and reminders take up context."

### C32 (FACT)
Separate reviewer, Claude Code docs: the code-review command reviews the diff in a fresh subagent that never saw the conversation and so is not swayed by the reasoning behind the code, and a second session is described as the easiest independent reviewer.

- Q18 [S2] https://code.claude.com/docs/en/best-practices.md
  "reviews the diff in a fresh subagent that never saw your conversation. It isn't swayed by the reasoning that produced the code."
- Q26 [S2] https://code.claude.com/docs/en/best-practices.md
  "A second session is also the easiest independent reviewer you can get."

### C33 (FACT)
Harness-design post: agents praise their own work, separating doer from judge is a strong lever, but the judge is still lenient by default (it talked itself out of problems it found) and had to be tuned by reading its logs.

- Q103 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "Separating the agent doing the work from the agent judging it proves to be a strong lever to address this issue."
- Q104 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "the evaluator is still an LLM that is inclined to be generous towards LLM-generated outputs."
- Q105 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "Out of the box, Claude is a poor QA agent."
- Q106 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "In early runs, I watched it identify legitimate issues, then talk itself into deciding they weren't a big deal and approve the work anyway."
- Q107 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "When asked to evaluate work they've produced, agents tend to respond by confidently praising the work"

### C34 (FACT)
Fable 5 page recommends separate fresh-context verifier subagents that check the work against the specification at set intervals, saying they tend to outperform self-critique.

- Q82 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "Separate, fresh-context verifier subagents tend to outperform self-critique."
- Q151 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "verifying your work with subagents against the specification."

### C35 (FACT)
Best-practices page: a fresh reviewer helps because it has not seen your reasoning, and the review prompt should say to skip style, since a reviewer asked for problems always finds something and fixing every finding adds needless layers and tests.

- Q24 [S2] https://code.claude.com/docs/en/best-practices.md
  "A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating."
- Q19 [S2] https://code.claude.com/docs/en/best-practices.md
  "If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen."

### C36 (FACT)
Counter-source on more review: for Opus 5 Anthropic says remove explicit verification and verify-with-a-subagent instructions because they cause over-verification; for Sonnet 5.5 at top effort the prompt that stopped self-started review rounds and reviewer subagents cut session cost by about a third with no change in quality.

- Q79 [S22] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md
  "instructions like these cause over-verification on Claude Opus 5, and removing them reduces wasted tokens with no loss in quality."
- Q80 [S22] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md
  "do not use subagents to verify or double-check your own work."
- Q75 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "this stopped the model from launching reviewer subagents and cut session cost by about a third, with no change in quality."
- Q78 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "Don't start extra rounds of review or hardening on your own, and don't launch reviewer sub-agents unless the user asked for a review."
- Q74 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "After it completes a task, it can start its own rounds of review and verification, sometimes with subagents if your harness provides them."

### C37 (FACT)
Harness-design post: the separate checker is worth its cost only when the task sits beyond what the current model does reliably alone; for tasks within its ability it became unnecessary overhead, and each harness piece should be re-tested when a new model arrives.

- Q108 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "The practical implication is that the evaluator is not a fixed yes-or-no decision. It is worth the cost when the task sits beyond what the current model does reliably solo."
- Q109 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "every component in a harness encodes an assumption about what the model can't do on its own"

### C38 (FACT)
Fable 5.2 page notes the model started using subagents to review its own work at the highest effort levels, which Fable 5.1 did not.

- Q70 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "Anthropic also observed Claude Fable 5.2 using subagents to review its own work in an agentic coding product at higher effort levels"

### C39 (FACT)
When to use subagents: for side work that would flood the main conversation with logs or search results, the subagent works in its own context and returns only a summary; use the main conversation when phases share significant context such as planning, implementation and testing.

- Q40 [S4] https://code.claude.com/docs/en/sub-agents.md
  "the subagent does that work in its own context and returns only the summary."
- Q117 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "Each subagent might explore extensively, using tens of thousands of tokens or more, but returns only a condensed, distilled summary of its work"
- Q43 [S4] https://code.claude.com/docs/en/sub-agents.md
  "Multiple phases share significant context, such as planning, implementation, and testing"

### C40 (FACT)
Context isolation: a subagent starts fresh and does not see the conversation history; the docs say the main conversation still has the full CLAUDE.md when it reads results and that a rule that must reach the subagent should be restated in the delegation prompt; Anthropic's research post says each subagent needs an objective, output format, tool guidance and clear boundaries.

- Q41 [S4] https://code.claude.com/docs/en/sub-agents.md
  "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."
- Q42 [S4] https://code.claude.com/docs/en/sub-agents.md
  "The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself."
- Q152 [S4] https://code.claude.com/docs/en/sub-agents.md
  "restate it in the prompt you give Claude when delegating."
- Q123 [S11] https://www.anthropic.com/engineering/multi-agent-research-system
  "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries. Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information."

### C41 (FACT)
Costs and limits: subagents mostly cost tokens (and may be slower because they start cold); Anthropic's multi-agent post says multi-agent runs use about 15 times the tokens of a chat and most coding tasks are a poor fit because few parts truly run in parallel.

- Q28 [S2] https://code.claude.com/docs/en/best-practices.md
  "What they cost you is mostly tokens, since every subagent sends its own requests and they count against the same usage as your main conversation."
- Q153 [S2] https://code.claude.com/docs/en/best-practices.md
  "so it can end up *slower* than doing the task where you are."
- Q27 [S2] https://code.claude.com/docs/en/best-practices.md
  "Subagents are still great for parallel work, keeping noisy output out of your way, and independent review, but each of those costs extra tokens."
- Q121 [S11] https://www.anthropic.com/engineering/multi-agent-research-system
  "multi-agent systems use about 15× more tokens than chats."
- Q122 [S11] https://www.anthropic.com/engineering/multi-agent-research-system
  "most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time."

### C42 (FACT)
Model choice: subagents inherit the main model unless set otherwise, the docs say Haiku suits simple subagent jobs, and the Fable 5.2 page warns subagents can be a large part of session cost so check which model they run on.

- Q29 [S2] https://code.claude.com/docs/en/best-practices.md
  "Haiku is a good fit for subagents doing simple jobs."
- Q145 [S4] https://code.claude.com/docs/en/sub-agents.md
  "inherits from the main conversation, unless you set"
- Q154 [S20] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md
  "subagents can account for a large part of what a session costs, so check which model your harness runs subagents on by default."

### C43 (FACT)
Anthropic notes Opus 4.6 and Opus 5 over-delegate to subagents and gives prompt text to damp it.

- Q57 [S5] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md
  "Claude Opus 4.6 has a strong tendency to use subagents and might spawn them in situations where a simpler, direct approach would suffice."
- Q81 [S22] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md
  "Claude Opus 5 delegates to subagents more readily than prior models."

### C44 (FACT)
Subagent results come back to the main Claude, which passes what is relevant to the next subagent when chaining.

- Q44 [S4] https://code.claude.com/docs/en/sub-agents.md
  "Each subagent completes its task and returns results to Claude, which then passes relevant context to the next subagent."

### C45 (INFERENCE)
(inferred) The official pages disagree by model on verifier subagents: Fable 5 recommends them, Opus 5 and Sonnet 5.5 pages say to remove or hold them back, and the best-practices page backs a fresh reviewer when the person asks for one; which applies depends on the model in use, and the choice belongs to the person directing the work.

- Q82 [S23] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5.md
  "Separate, fresh-context verifier subagents tend to outperform self-critique."
- Q80 [S22] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5.md
  "do not use subagents to verify or double-check your own work."
- Q78 [S21] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5.md
  "Don't start extra rounds of review or hardening on your own, and don't launch reviewer sub-agents unless the user asked for a review."
- Q24 [S2] https://code.claude.com/docs/en/best-practices.md
  "A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating."

### C46 (INFERENCE)
(inferred) The 200-line guidance is per file and the docs say imports do not cut the cost, so the combined load from several files counts; the exact combined limit is not stated in the page text I read.

- Q3 [S1] https://code.claude.com/docs/en/memory.md
  "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
- Q4 [S1] https://code.claude.com/docs/en/memory.md
  "help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them."
- Q147 [S1] https://code.claude.com/docs/en/memory.md
  "You also see a warning when files that are each within that length add up past a combined limit at session start."

### C47 (FACT)
Local count run this session (wc -lc): the global CLAUDE.md is 77 lines and the Battery AGENTS.md is 133 lines (24259 bytes); each is under the 200-line figure. This does not show which files load together in any one session.

- Q138 [S32] /Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-10-what-does-anthropic-official-guidance-sa/test-1.txt
  "77 5723 /Users/andre.richardson/.claude/CLAUDE.md"
- Q139 [S32] /Users/andre.richardson/Documents/jackson-richards/workspace/research/2026-11-10-what-does-anthropic-official-guidance-sa/test-1.txt
  "133 24259 /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md"

### C48 (FACT)
Dates shown on the engineering posts: long-running agents Nov 26, 2025; harness design Mar 24, 2026; context engineering Sep 29, 2025; multi-agent research Jun 13, 2025; old Claude Code best practices Apr 18, 2025 (page at anthropic.com/research, labelled Team Engineering, marked no longer maintained); C compiler Feb 5, 2026; the Claude Code and platform docs pages show no date in the fetched text.

- Q102 [S8] https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  "Published Nov 26, 2025 Team Engineering"
- Q113 [S24] https://www.anthropic.com/engineering/harness-design-long-running-apps
  "Published Mar 24, 2026 Team Engineering"
- Q119 [S9] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  "Published Sep 29, 2025 Team Engineering"
- Q125 [S11] https://www.anthropic.com/engineering/multi-agent-research-system
  "Published Jun 13, 2025 Team Engineering"
- Q130 [S26] https://www.anthropic.com/research/claude-code-best-practices
  "Published Apr 18, 2025 Team Engineering"
- Q133 [S27] https://www.anthropic.com/engineering/building-c-compiler
  "Published Feb 5, 2026 Team Engineering"

### C49 (FACT)
(Outside the caller's official list: claude.com/blog, not docs or anthropic.com engineering; shown only for completeness and not relied on above.) Claude's blog on steering Claude Code says each way of giving instructions trades context cost against authority, and hooks cost little context because the instruction lives outside the context window.

- Q136 [S25] https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more
  "Each method trades context cost against authority."
- Q137 [S25] https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more
  "Hooks have low context costs because the configuration or instruction lives outside the main context window."

### C50 (UNKNOWN)
No official page I opened gives a number of review rounds that is best, or says that more rounds make results worse by count; I searched the pages listed in this record and the evidence is only the cost and over-verification warnings above.


### C51 (UNKNOWN)
The exact combined size limit for several instruction files together, and the last-updated dates of the docs pages, were not found in the text I read.


### C52 (INFERENCE)
(inferred) The docs say the built-in Explore and Plan helpers start without CLAUDE.md files and subagents do not load the main conversation's auto memory, so a standing rule kept only in auto memory (or only in CLAUDE.md, for Explore and Plan) does not reach those helpers unless it is restated in the delegation prompt.

- Q155 [S4] https://code.claude.com/docs/en/sub-agents.md
  "Explore and Plan start without your CLAUDE.md files and the git status snapshot to keep research fast and inexpensive."
- Q156 [S4] https://code.claude.com/docs/en/sub-agents.md
  "**Auto memory**: the main conversation's [auto memory](https://code.claude.com/docs/en/memory.md#auto-memory) isn't loaded."
- Q42 [S4] https://code.claude.com/docs/en/sub-agents.md
  "The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself."

## Your questions, and which claims answer each
- CLAUDE.md and memory: how well followed, how to write, size, emphasis: C1 to C6, C46, C47 (local line counts).
- Hooks as enforcement: C7 to C9, C49 (outside official list).
- Long-horizon tasks, state tracking, verification, test-first: C15 to C19, C26. For test-first, the only official wording found is in C18: ask the model to create tests before starting work and track them in a structured file.
- Not over-claiming completion, stopping early, declaring victory, and the fixes: C15, C22 to C28.
- Plan-then-act: C29. Checklists and task lists: C30, C31.
- Separate fresh-context reviewer: C32 to C38, C45.
- Subagents (when, isolation, returns, model choice): C39 to C44, C52.
- Context rot and compaction: C10, C11, C19, C20, C21.
- Counter-sources (more instructions or more review can hurt): C5, C12, C13, C14, C21, C31, C36, C37, C41, C43, C50.

## Not done
- Number of review rounds that is best, or an official statement that more rounds make results worse by count: no opened official page gives one; only cost and over-verification warnings exist (C36, C37; C50 records the gap).
- Exact combined size limit for several instruction files together: the docs say a warning appears when files that are each within the limit add up past a combined limit, but the page text I read gives no number (C51).
- Last-updated dates for the code.claude.com and platform.claude.com pages: none shown in the fetched text.
- A single official page on test-first for Claude Code work: not found beyond the one sentence in the prompting best-practices page (C18).
- Model-specific pages for Sonnet 5, Opus 4.8 and Haiku 5.5 were not opened; only Fable 5.2, Fable 5, Sonnet 5.5, Opus 5 and Opus 5.5 were.
- S15, S16, S18, S19 were saved but not read in full, so nothing is claimed from them.
- The independent checker (armoury-reviewer) could not run: not in this session's agent list.
