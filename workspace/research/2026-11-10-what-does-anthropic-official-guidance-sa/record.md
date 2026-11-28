# Research record
QUESTION: What does Anthropic official guidance say Claude Code and the person directing it should do on long multi-step tasks so the agent follows all standing instructions, does not declare work finished early, keeps state across a long session and restart, and uses subagents and reviewers well?
SUCCESS: Exact quotes with links from official Anthropic pages on CLAUDE.md length and specificity, hooks, long-horizon prompting, verification, plan-then-act, subagents, context limits and compaction, task lists, premature completion, plus counter-sources
STARTED: 2026-11-10T16:53:54

## Disclosures (read first)
- Mode: Thorough, run in the main agent; no helper agents were used. The Thorough plan below was written after the first searches, not before.
- The independent checker named in thorough.md (armoury-reviewer) is not in this session's agent list, so that independent check did not run.
- The red-team step: the jx-logic-red-teaming-ideas skill was loaded; the isolated devils-advocate tool was not run; my own attack on the draft is in the Red-team section below.
- Pages saved but not cited and not read in full: S15 (code-review-local), S16 (common-workflows), S18 (compaction API page), S19 (memory tool page). S6 is the same file as S5 and S10 is the same page as S2 (redirects).
- S25 (claude.com/blog) and S26 (anthropic.com/research, labelled Team Engineering, marked no longer maintained) are outside or at the edge of the caller's official list; S25 is not relied on, and S26 is used only as the old-advice side of the emphasis comparison.
- Record folder is the default place (workspace/research); raw copies of every saved page were also copied into the folder the caller named.

## Plan (written after searching)
Decision informed: what Jackson and an agent should change in how they run long multi-step work. Subquestions: (a) rule-following and file size, (b) hooks, (c) premature completion, (d) state across sessions, (e) plan and verify, (f) subagents and reviewers, (g) context limits, (h) task lists, (i) counter-sources. Rival answer: more instructions and more review always help. Stop: dry round.

## Search log
Docs fetched via .md addresses on code.claude.com and platform.claude.com | 2026-11-10 | S1-S7, S13-S23, S28-S31 | none blocked | no
Engineering posts on anthropic.com | 2026-11-10 | S8, S9, S11, S12, S24, S26, S27 | none blocked | no
Claude blog steering post | 2026-11-10 | S25 | none blocked | no
web search harness design and Claude Code best practices | 2026-11-10 | titles and addresses only, used as leads | none | no
local wc of instruction files | 2026-11-10 | S32 | none | no
Counter-source searches: sections on emphasis, over-verification, caution build-up, 15x tokens, checklists off by default | 2026-11-10 | S2, S20, S21, S22, S11, S29 | none | no

## Quotes
Q1 S1 "Claude treats them as context, not enforced configuration."
Q2 S1 "The more specific and concise your instructions, the more consistently Claude follows them."
Q3 S1 "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence."
Q4 S1 "help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them."
Q5 S1 "if two instructions contradict each other, Claude may pick one arbitrarily."
Q6 S1 "there's no guarantee of strict compliance, especially for vague or conflicting instructions."
Q7 S1 "Hooks execute as shell commands at fixed lifecycle events and apply regardless of what Claude decides to do."
Q8 S1 "Add conversation-only instructions to CLAUDE.md to make them persist."
Q9 S1 "it cuts content Claude can derive from the codebase, such as directory layouts, dependency lists, and architecture overviews, and keeps pitfalls, rationale, and conventions that differ from tool defaults."
Q10 S1 "Write instructions that are concrete enough to verify"
Q11 S2 "Claude Code applies this every time, no matter what the model decided to do."
Q12 S2 "no matter how strongly you word it, whether Claude follows that line on a given turn is still Claude's call."
Q13 S2 "line and Claude still misses it, that's a sign the line belongs in a hook."
Q14 S2 "adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions"
Q15 S2 "every line in it takes a little of Claude's attention on *every* task, whether it's relevant or not."
Q16 S2 "If something has to happen every time, make it a hook, a deny rule, or a managed setting."
Q17 S2 "on its own tells you very little, and reading the output is faster than rerunning the check yourself."
Q18 S2 "reviews the diff in a fresh subagent that never saw your conversation. It isn't swayed by the reasoning that produced the code."
Q19 S2 "If you fix every finding, you end up with extra abstraction layers and tests for cases that can't happen."
Q20 S2 "where Claude sometimes ends a turn with a progress summary while items are still open, and the goal sends it back."
Q21 S2 "runs your script whenever Claude tries to end its turn, and sends Claude back to work if the script exits with code 2."
Q22 S2 "Current ones follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule."
Q23 S2 "Current models usually carry on through an agreed task without being told, and lines like that are more likely to cause over-work than fix a stall."
Q24 S2 "A fresh reviewer does help, because it hasn't seen your reasoning, which is a different thing from delegating."
Q25 S2 "Whatever the scope, keep the enforced set small. Every hook and deny rule will occasionally fire when it shouldn't"
Q26 S2 "A second session is also the easiest independent reviewer you can get."
Q27 S2 "Subagents are still great for parallel work, keeping noisy output out of your way, and independent review, but each of those costs extra tokens."
Q28 S2 "What they cost you is mostly tokens, since every subagent sends its own requests and they count against the same usage as your main conversation."
Q29 S2 "Haiku is a good fit for subagents doing simple jobs."
Q30 S2 "start a fresh session to build from it, so the build begins with a clean context and a written definition of done."
Q31 S2 "For the model itself, the default Opus 5.5 handles most coding well and Sonnet costs less on routine work."
Q32 S7 "As you work, context fills up. Claude compacts automatically, but instructions from early in the conversation can get lost."
Q33 S7 "The summary keeps your requests and key code snippets, but detailed instructions from early in the conversation may be lost."
Q34 S13 "Path-scoped rules and nested CLAUDE.md files load into message history when Claude reads, writes, or edits their trigger file, so compaction summarizes them away with everything else."
Q35 S13 "Truncation keeps the start of the file, so put the most important instructions near the top of"
Q36 S3 "which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them."
Q37 S3 "When Claude's context window fills up, compaction summarizes the conversation to free space. This can lose important details."
Q38 S3 "Claude Code overrides a Stop hook after it blocks eight times in a row with no tool call from Claude in between."
Q39 S3 "hooks fire whenever Claude finishes responding, not only at task completion."
Q40 S4 "the subagent does that work in its own context and returns only the summary."
Q41 S4 "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."
Q42 S4 "The main conversation still has your full CLAUDE.md when it reads these subagents' results, so most rules don't need to reach the subagent itself."
Q43 S4 "Multiple phases share significant context, such as planning, implementation, and testing"
Q44 S4 "Each subagent completes its task and returns results to Claude, which then passes relevant context to the next subagent."
Q45 S14 "completion is decided by a fresh model rather than the one doing the work."
Q46 S14 "It doesn't run commands or read files independently, so write the condition as something Claude's own output can demonstrate."
Q47 S14 "To bound how long a goal runs, include a turn or time clause in the condition"
Q48 S5 "Claude maintains orientation across extended sessions by focusing on incremental progress, making steady advances on a few things at a time rather than attempting everything at once."
Q49 S5 "Otherwise, Claude might sometimes naturally attempt to bring its work to a close as it approaches the context limit."
Q50 S5 "Ask Claude to create tests before starting work and keep track of them in a structured format"
Q51 S5 "Claude’s latest models are extremely effective at discovering state from the local filesystem."
Q52 S5 "Git provides a log of what’s been done and checkpoints that can be restored."
Q53 S5 "As the length of autonomous tasks grows, Claude needs to verify correctness without continuous human feedback."
Q54 S5 "Claude can sometimes focus too heavily on making tests pass at the expense of more general solutions"
Q55 S5 "Claude 4.6 models are more proactive and might overtrigger on instructions that were needed for previous models."
Q56 S5 "Claude Opus 4.5 and Claude Opus 4.6 have a tendency to overengineer by creating extra files, adding unnecessary abstractions, or building in flexibility that wasn’t requested."
Q57 S5 "Claude Opus 4.6 has a strong tendency to use subagents and might spawn them in situations where a simpler, direct approach would suffice."
Q58 S5 "This catches errors reliably, especially for coding and math."
Q59 S5 "Review progress.txt, tests.json, and the git logs."
Q60 S5 "consider starting with a brand new context window rather than using compaction."
Q61 S5 "Always be as persistent and autonomous as possible and complete tasks fully"
Q62 S20 "On long, multistep tasks, Claude Fable 5.2 sometimes ends a turn before the work is done."
Q63 S20 "With a version of this text, about half as many sessions ended with doable work left."
Q64 S20 "The text removed most endings that ask permission or offer to continue, but not endings that list what remains and then stop."
Q65 S20 "Cautious instructions build up wherever context carries over: memory, notes, instruction files, and messages between agents."
Q66 S20 "Memory files, notes, and instruction files collect cautions over time, and the model might have written some of them itself."
Q67 S20 "rewrite absolute rules so that they state their scope and reason."
Q68 S20 "With those notes in context, and with nothing in the prompt that allowed retries, the model retried after a tool was busy in about four in ten tries, down from nearly all without those notes."
Q69 S20 "In the new description, state what a subagent adds to the cost of a session, say when delegation is worth it and when it isn’t, and tell the model how to brief a subagent that it starts."
Q70 S20 "Anthropic also observed Claude Fable 5.2 using subagents to review its own work in an agentic coding product at higher effort levels"
Q71 S21 "the model sometimes checks in before the work is done. It might pause to confirm a plan, ask a question it could answer itself, or stop after one part of a multipart task to ask whether to continue."
Q72 S21 "Keep working until everything the user asked for is done, and only stop to ask when you can't go on without the user or before a risky step."
Q73 S21 "When the work the user asked for is done and checked, stop and report. Don't add features, tests, files, docs or refactors that weren't asked for."
Q74 S21 "After it completes a task, it can start its own rounds of review and verification, sometimes with subagents if your harness provides them."
Q75 S21 "this stopped the model from launching reviewer subagents and cut session cost by about a third, with no change in quality."
Q76 S21 "it sometimes reports a change as done without running a check that exercises it."
Q77 S21 "run a real check that exercises the change before reporting it done"
Q78 S21 "Don't start extra rounds of review or hardening on your own, and don't launch reviewer sub-agents unless the user asked for a review."
Q79 S22 "instructions like these cause over-verification on Claude Opus 5, and removing them reduces wasted tokens with no loss in quality."
Q80 S22 "do not use subagents to verify or double-check your own work."
Q81 S22 "Claude Opus 5 delegates to subagents more readily than prior models."
Q82 S23 "Separate, fresh-context verifier subagents tend to outperform self-critique."
Q83 S23 "In Anthropic’s testing, this nearly eliminated fabricated status reports even on tasks designed to elicit them:"
Q84 S23 "Before reporting progress, audit each claim against a tool result from this session."
Q85 S23 "Skills developed for prior models are often too prescriptive for Claude Fable 5 and can degrade output quality."
Q86 S23 "Claude Fable 5 sustains productive output over extended periods, completing multiday, goal-directed runs with strong instruction retention across long, complex tasks."
Q87 S31 "Treat a text-only end of turn as a report rather than as proof the task is done. Keep the task’s parts in a checklist the model updates, such as a to-do tool or a file."
Q88 S31 "You can also state the completion condition up front and have a separate, smaller model check the conversation against it at each end of turn"
Q89 S31 "stop after two or three automatic continuations on the same task rather than repeating them indefinitely, so that a run that is genuinely stuck ends and can be reviewed."
Q90 S31 "If something the model started is still running, such as a background command or a subagent, don’t treat the task as done yet"
Q91 S8 "After some features had already been built, a later agent instance would look around, see that progress had been made, and declare the job done."
Q92 S8 "Claude declares victory on the entire project too early."
Q93 S8 "Claude marks features as done prematurely."
Q94 S8 "One final major failure mode that we observed was Claude’s tendency to mark a feature as complete without proper testing."
Q95 S8 "Providing Claude with these kinds of testing tools dramatically improved performance"
Q96 S8 "This happens even with compaction, which doesn’t always pass perfectly clear instructions to the next agent."
Q97 S8 "However, compaction isn’t sufficient."
Q98 S8 "The key insight here was finding a way for agents to quickly understand the state of work when starting with a fresh context window, which is accomplished with the claude-progress.txt file alongside the git history."
Q99 S8 "we found that the best way to elicit this behavior was to ask the model to commit its progress to git with descriptive commit messages and to write summaries of its progress in a progress file."
Q100 S8 "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files."
Q101 S8 "the next iteration of the coding agent was then asked to work on only one feature at a time."
Q102 S8 "Published Nov 26, 2025 Team Engineering"
Q103 S24 "Separating the agent doing the work from the agent judging it proves to be a strong lever to address this issue."
Q104 S24 "the evaluator is still an LLM that is inclined to be generous towards LLM-generated outputs."
Q105 S24 "Out of the box, Claude is a poor QA agent."
Q106 S24 "In early runs, I watched it identify legitimate issues, then talk itself into deciding they weren't a big deal and approve the work anyway."
Q107 S24 "When asked to evaluate work they've produced, agents tend to respond by confidently praising the work"
Q108 S24 "The practical implication is that the evaluator is not a fixed yes-or-no decision. It is worth the cost when the task sits beyond what the current model does reliably solo."
Q109 S24 "every component in a harness encodes an assumption about what the model can't do on its own"
Q110 S24 "in which they begin wrapping up work prematurely as they approach what they believe is their context limit."
Q111 S24 "The generator proposed what it would build and how success would be verified, and the evaluator reviewed that proposal to make sure the generator was building the right thing."
Q112 S24 "The harness was over 20x more expensive, but the difference in output quality was immediately apparent."
Q113 S24 "Published Mar 24, 2026 Team Engineering"
Q114 S9 "as the number of tokens in the context window increases, the model’s ability to accurately recall information from that context decreases."
Q115 S9 "good context engineering means finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."
Q116 S9 "this simple pattern allows the agent to track progress across complex tasks"
Q117 S9 "Each subagent might explore extensively, using tens of thousands of tokens or more, but returns only a condensed, distilled summary of its work"
Q118 S9 "engineers hardcoding complex, brittle logic in their prompts to elicit exact agentic behavior. This approach creates fragility and increases maintenance complexity over time."
Q119 S9 "Published Sep 29, 2025 Team Engineering"
Q120 S17 "As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*."
Q121 S11 "multi-agent systems use about 15× more tokens than chats."
Q122 S11 "most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time."
Q123 S11 "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries. Without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information."
Q124 S11 "When context limits approach, agents can spawn fresh subagents with clean contexts while maintaining continuity through careful handoffs."
Q125 S11 "Published Jun 13, 2025 Team Engineering"
Q126 S26 "This blog post is no longer maintained. For the most current Claude Code best practices, please refer to the official documentation"
Q127 S26 "often tune instructions (e.g. adding emphasis with "IMPORTANT" or "YOU MUST") to improve adherence."
Q128 S26 "improve performance by having Claude use a Markdown file (or even a GitHub issue!) as a checklist and working scratchpad"
Q129 S26 "Telling Claude to use subagents to verify details or investigate particular questions it might have, especially early on in a conversation or task, tends to preserve context availability without much downside in terms of lost efficiency."
Q130 S26 "Published Apr 18, 2025 Team Engineering"
Q131 S27 "So it’s important that the task verifier is nearly perfect, otherwise Claude will solve the wrong problem."
Q132 S27 "the model may solve part of it, but eventually it will stop and wait for continued input"
Q133 S27 "Published Feb 5, 2026 Team Engineering"
Q134 S29 "On newer models, Claude keeps track of multi-step work without a written checklist, and the tools' definitions and reminders take up context."
Q135 S28 "Plan mode tells Claude to research and propose changes without making them."
Q136 S25 "Each method trades context cost against authority."
Q137 S25 "Hooks have low context costs because the configuration or instruction lives outside the main context window."
Q138 S32 "77 5723 /Users/andre.richardson/.claude/CLAUDE.md"
Q139 S32 "133 24259 /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md"
Q140 S2 "Most current models have a 1M-token window and compaction happens on its own, so running out is rare."
Q141 S21 "so sessions at those levels run longer and cost more."
Q142 S20 "Output tokens rose by about 30 percent."
Q143 S26 "you can have Claude create a document or a GitHub issue with its plan so that you can reset to this spot"
Q144 S24 "Without the planner, the generator under-scoped"
Q145 S4 "inherits from the main conversation, unless you set"
Q146 S20 "so check which model your harness runs subagents on by default."
Q147 S1 "You also see a warning when files that are each within that length add up past a combined limit at session start."
Q148 S2 "asks *another model* to decide, so it isn't deterministic either."
Q149 S2 "Claude Code is built in a way that, in most cases, your first plain prompt in a fresh session already does the right thing"
Q150 S3 "to re-inject critical context after every compaction."
Q151 S23 "verifying your work with subagents against the specification."
Q152 S4 "restate it in the prompt you give Claude when delegating."
Q153 S2 "so it can end up *slower* than doing the task where you are."
Q154 S20 "subagents can account for a large part of what a session costs, so check which model your harness runs subagents on by default."
Q155 S4 "Explore and Plan start without your CLAUDE.md files and the git status snapshot to keep research fast and inexpensive."
Q156 S4 "**Auto memory**: the main conversation's [auto memory](https://code.claude.com/docs/en/memory.md#auto-memory) isn't loaded."

## Claims
C1 FACT [Q1, Q6, Q12]: Anthropic says CLAUDE.md and memory files are only context that Claude reads and tries to follow; they are not enforced, there is no guarantee of strict compliance, and even strong wording leaves each turn up to Claude.
C2 FACT [Q3, Q4, Q15]: Size guidance is stated: aim under 200 lines per CLAUDE.md file because longer files use more context and lower how well rules are followed; splitting into imported files does not cut that cost; and every line takes some of Claude's attention on every task.
C3 FACT [Q10, Q2, Q5, Q6]: Writing guidance: make each instruction concrete enough to check, keep them specific and short, and remove contradictions because Claude may pick one of two conflicting rules arbitrarily.
C4 FACT [Q9]: The docs say to cut what Claude can work out from the code itself (folder layouts, dependency lists, architecture overviews) and keep pitfalls, reasons and conventions that differ from tool defaults.
C5 FACT [Q127, Q126, Q14, Q22]: Emphasis changed: the 2025 blog said Anthropic tuned lines with IMPORTANT or YOU MUST, but that post (at anthropic.com/research, labelled Team Engineering) is marked no longer maintained, and the current docs say adding IMPORTANT probably will not fix a missed line and that piling on emphasis mostly makes Claude over-apply the rule.
C6 FACT [Q14, Q13]: The current docs' stated fix for a line Claude keeps missing: either the file is too long and the line is getting lost (shorten the file), or it is a no-exceptions rule that belongs in a hook.
C7 FACT [Q36, Q11, Q16, Q7]: Hooks are Anthropic's stated way to make a rule hold every time: the hooks guide says certain actions always happen rather than relying on the model to choose to run them, and the best-practices page says anything that must happen every time should be a hook, deny rule or managed setting.
C8 FACT [Q148, Q25]: Limits on hooks: prompt-type and agent-type hooks ask another model to decide so they are not deterministic, and the docs advise keeping the enforced set small because every hook and deny rule will sometimes fire when it should not.
C9 FACT [Q21, Q38, Q39]: A Stop hook runs when Claude tries to end its turn and can send it back to work (exit code 2), but Claude Code overrides it after eight blocks in a row with no tool call between, and Stop hooks fire whenever Claude finishes responding, not only at task completion.
C10 FACT [Q32, Q33, Q8, Q37, Q150]: After compaction, instructions given only in the conversation can be lost; the fix stated is to put persistent rules in CLAUDE.md, and the hooks guide offers a SessionStart hook to re-inject key context after compaction.
C11 FACT [Q34, Q35]: What survives compaction depends on how a rule was loaded: path-scoped rules and nested CLAUDE.md files are summarized away with the rest of the conversation, and long skill files are cut from the end, so the most important lines should go at the top.
C12 FACT [Q65, Q66, Q67, Q68]: Counter-source on too many rules: Anthropic's Fable 5.2 page says cautions pile up in memory, notes, instruction files and messages between agents; the model follows them closely and in their test one old 'never retry' note changed behavior from nearly always retrying to retrying about four times in ten; the fix is to delete cautions whose reason is gone and write each absolute rule with its scope and reason.
C13 FACT [Q85, Q55, Q118]: More instructions can make things worse: Anthropic says older prescriptive skills can lower output quality on Fable 5, that Claude 4.6 models can over-react to anti-laziness lines written for older models, and that hard-coded complex prompt logic is fragile.
C14 FACT [Q149, Q23]: Counter-source on over-prompting: the best-practices page says a plain first prompt in a fresh session usually already does the right thing, and that telling Claude to keep going or not be lazy is more likely to cause over-work than fix a stall.
C15 FACT [Q91, Q92, Q93, Q94]: Anthropic's long-running-agent post names the failure: a later agent looks around, sees progress and declares the job done; it also lists declaring victory too early and marking features done prematurely, and marking a feature complete without proper end-to-end testing.
C16 FACT [Q100, Q101, Q95]: Anthropic's fix there: a structured feature list file (JSON, because the model is less likely to overwrite it than Markdown) with every feature starting as failing, one feature at a time, and real browser-testing tools, which dramatically improved results.
C17 FACT [Q98, Q99, Q52, Q59]: State across sessions and restarts: keep a progress notes file plus git history so a fresh session can learn the state, commit with descriptive messages at the end of each piece, and have the next session start by reading the progress file, test list and git log.
C18 FACT [Q48, Q50, Q53]: The prompting best-practices page says to set up a framework in the first context window (tests, setup scripts), track tests in a structured file, emphasize incremental progress, and give Claude tools to verify its own work as tasks get long.
C19 FACT [Q60, Q97, Q96]: On restart versus compaction: the prompting guide says consider a brand new context window over compaction because the model discovers state from the file system, and the harness post says compaction alone was not sufficient and does not always pass clear instructions to the next agent.
C20 FACT [Q114, Q120, Q110, Q115]: Context rot is an official term: as the number of tokens grows the model recalls less accurately, so Anthropic says to keep the smallest set of high-signal tokens; the harness-design post adds 'context anxiety', where some models wrap up work early as they near what they believe is their limit.
C21 FACT [Q140]: Counter-source: the current best-practices page lists 'manage the context window aggressively' as old advice, saying running out is rare now, though clearing between tasks is still worth doing.
C22 FACT [Q87, Q88, Q89, Q90]: Fix for stopping early on Opus 5.5: treat a text-only end of turn as a report, not proof of completion; keep parts in a checklist; send a message naming open items; optionally have a separate smaller model check a stated completion condition each turn; stop after two or three automatic continuations; and do not treat the task as done while a background command or subagent is running.
C23 FACT [Q62, Q63, Q64, Q142]: Fable 5.2 page: on long multistep tasks it sometimes ends a turn before the work is done; Anthropic's suggested system-prompt text halved sessions ending with doable work left, did not remove endings that list what remains and stop, and raised output tokens by about 30 percent.
C24 FACT [Q71, Q72, Q141, Q76, Q77]: Sonnet 5.5 page (the model running this research): at lower effort it can check in early or report a change done without running a check; Anthropic gives prompt text for both, and says the keep-working text makes sessions run longer and cost more.
C25 FACT [Q84, Q83]: Fable 5 page: asking the model to audit each progress claim against a tool result from this session nearly eliminated fabricated status reports in Anthropic's testing.
C26 FACT [Q17, Q20, Q131]: For correctness evidence, the docs say to ask for the command and its output (a bare 'all tests pass' tells you little), the /goal feature matters for long background runs where Claude sometimes ends a turn with items still open, and the compiler post says the checker must be nearly perfect or Claude solves the wrong problem.
C27 FACT [Q45, Q46, Q47]: The /goal command lets a separate evaluator model decide completion after each turn, but that evaluator only reads what Claude has shown in the conversation, and a turn or time limit can be written into the condition.
C28 FACT [Q132]: The agent-team post says an ordinary Claude Code session on a long problem may solve part and then stop and wait for input, which is why that author used a loop.
C29 FACT [Q135, Q30, Q143, Q144, Q111]: Plan-then-act: plan mode researches and proposes without editing until you approve; the docs suggest writing a SPEC.md and building from it in a fresh session; the 2025 post suggested saving the plan to a document or issue to reset to; Anthropic's harness post found that without a planner the generator under-scoped, and had builder and checker agree on what done looks like before coding.
C30 FACT [Q128, Q116, Q87]: Checklists and notes: Anthropic recommends a Markdown file or issue as a checklist for large multi-step jobs (fix and verify each item before checking it off), a to-do list or NOTES file for progress across many tool calls, and a checklist the model updates in unattended runs.
C31 FACT [Q134]: Counter-source: the tools reference says the task-list tools are off by default on newer models because those models keep track of multi-step work without a written checklist and the tool text takes up context.
C32 FACT [Q18, Q26]: Separate reviewer, Claude Code docs: the code-review command reviews the diff in a fresh subagent that never saw the conversation and so is not swayed by the reasoning behind the code, and a second session is described as the easiest independent reviewer.
C33 FACT [Q103, Q104, Q105, Q106, Q107]: Harness-design post: agents praise their own work, separating doer from judge is a strong lever, but the judge is still lenient by default (it talked itself out of problems it found) and had to be tuned by reading its logs.
C34 FACT [Q82, Q151]: Fable 5 page recommends separate fresh-context verifier subagents that check the work against the specification at set intervals, saying they tend to outperform self-critique.
C35 FACT [Q24, Q19]: Best-practices page: a fresh reviewer helps because it has not seen your reasoning, and the review prompt should say to skip style, since a reviewer asked for problems always finds something and fixing every finding adds needless layers and tests.
C36 FACT [Q79, Q80, Q75, Q78, Q74]: Counter-source on more review: for Opus 5 Anthropic says remove explicit verification and verify-with-a-subagent instructions because they cause over-verification; for Sonnet 5.5 at top effort the prompt that stopped self-started review rounds and reviewer subagents cut session cost by about a third with no change in quality.
C37 FACT [Q108, Q109]: Harness-design post: the separate checker is worth its cost only when the task sits beyond what the current model does reliably alone; for tasks within its ability it became unnecessary overhead, and each harness piece should be re-tested when a new model arrives.
C38 FACT [Q70]: Fable 5.2 page notes the model started using subagents to review its own work at the highest effort levels, which Fable 5.1 did not.
C39 FACT [Q40, Q117, Q43]: When to use subagents: for side work that would flood the main conversation with logs or search results, the subagent works in its own context and returns only a summary; use the main conversation when phases share significant context such as planning, implementation and testing.
C40 FACT [Q41, Q42, Q152, Q123]: Context isolation: a subagent starts fresh and does not see the conversation history; the docs say the main conversation still has the full CLAUDE.md when it reads results and that a rule that must reach the subagent should be restated in the delegation prompt; Anthropic's research post says each subagent needs an objective, output format, tool guidance and clear boundaries.
C41 FACT [Q28, Q153, Q27, Q121, Q122]: Costs and limits: subagents mostly cost tokens (and may be slower because they start cold); Anthropic's multi-agent post says multi-agent runs use about 15 times the tokens of a chat and most coding tasks are a poor fit because few parts truly run in parallel.
C42 FACT [Q29, Q145, Q154]: Model choice: subagents inherit the main model unless set otherwise, the docs say Haiku suits simple subagent jobs, and the Fable 5.2 page warns subagents can be a large part of session cost so check which model they run on.
C43 FACT [Q57, Q81]: Anthropic notes Opus 4.6 and Opus 5 over-delegate to subagents and gives prompt text to damp it.
C44 FACT [Q44]: Subagent results come back to the main Claude, which passes what is relevant to the next subagent when chaining.
C45 INFERENCE [Q82, Q80, Q78, Q24]: (inferred) The official pages disagree by model on verifier subagents: Fable 5 recommends them, Opus 5 and Sonnet 5.5 pages say to remove or hold them back, and the best-practices page backs a fresh reviewer when the person asks for one; which applies depends on the model in use, and the choice belongs to the person directing the work.
C46 INFERENCE [Q3, Q4, Q147]: (inferred) The 200-line guidance is per file and the docs say imports do not cut the cost, so the combined load from several files counts; the exact combined limit is not stated in the page text I read.
C47 FACT [Q138, Q139]: Local count run this session (wc -lc): the global CLAUDE.md is 77 lines and the Battery AGENTS.md is 133 lines (24259 bytes); each is under the 200-line figure. This does not show which files load together in any one session.
C48 FACT [Q102, Q113, Q119, Q125, Q130, Q133]: Dates shown on the engineering posts: long-running agents Nov 26, 2025; harness design Mar 24, 2026; context engineering Sep 29, 2025; multi-agent research Jun 13, 2025; old Claude Code best practices Apr 18, 2025 (page at anthropic.com/research, labelled Team Engineering, marked no longer maintained); C compiler Feb 5, 2026; the Claude Code and platform docs pages show no date in the fetched text.
C49 FACT [Q136, Q137]: (Outside the caller's official list: claude.com/blog, not docs or anthropic.com engineering; shown only for completeness and not relied on above.) Claude's blog on steering Claude Code says each way of giving instructions trades context cost against authority, and hooks cost little context because the instruction lives outside the context window.
C50 UNKNOWN []: No official page I opened gives a number of review rounds that is best, or says that more rounds make results worse by count; I searched the pages listed in this record and the evidence is only the cost and over-verification warnings above.
C51 UNKNOWN []: The exact combined size limit for several instruction files together, and the last-updated dates of the docs pages, were not found in the text I read.
C52 INFERENCE [Q155, Q156, Q42]: (inferred) The docs say the built-in Explore and Plan helpers start without CLAUDE.md files and subagents do not load the main conversation's auto memory, so a standing rule kept only in auto memory (or only in CLAUDE.md, for Explore and Plan) does not reach those helpers unless it is restated in the delegation prompt.

## Red-team (my own attack on the draft claims)
- Attack: quotes from different models were blended. Guard: each model-specific claim names its model; the verifier-subagent disagreement is stated as a conflict, not resolved.
- Attack: a quote may not support its claim. Guard: the check only proves a quote exists in its page; a reader must open each pairing.
- Attack: the 2025 blog and current docs differ on emphasis. Guard: the blog's own banner says it is not maintained; the current docs are treated as governing.
- Attack: the page says nothing numeric about review rounds. Guard: recorded as UNKNOWN, not filled in.
- Attack: Claude Code docs pages show no date. Guard: stated as no date shown, fetched 2026-11-10.
