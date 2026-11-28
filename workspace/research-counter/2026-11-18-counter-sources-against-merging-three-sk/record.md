# Research record
QUESTION: Counter-sources against merging three skills into one 8-step protocol for Claude Code and Codex
SUCCESS: For each of (a)-(e), strongest counter-source with exact quote, or plain statement that none found plus searches run
STARTED: 2026-11-18T05:28:23

## Search log
S1 | WebSearch "Claude Code skills best practices description length..." | 2026-11-18 | opened S1,S2 | none blocked
S2 | WebSearch "Codex agent skills SKILL.md .agents/skills description budget" | opened S3 | none
S3 | WebSearch "LLMs cannot self-correct reasoning yet same model reviewer blind spots" | opened S5,S9,S10,S22 | none
S4 | WebSearch "LLM self-preference bias evaluators" | opened S4 | none
S5 | WebSearch "How many instructions can LLMs follow at once" | opened S7,S23 | none
S6 | WebSearch "multi-agent debate fails to outperform" | opened S8,S26 | none
S7 | WebSearch "Codex subagents custom agents TOML" | opened S6 | none
S8 | WebSearch "Self-Refine diminishing returns iterations" | opened S17,S21,S18,S19 | S18/S19 abstract pages saved, but the claims about a fourth iteration made in the search summary were NOT found in the saved text (UNKNOWN)
S9 | WebSearch "fail fast cheap checks first pipeline order" | opened S15,S16 | none
S10 | WebSearch "AI code review agents false positives" | opened S13,S14 | none
S11 | WebSearch "agent skills evaluation ... focused vs comprehensive" and "SkillsBench ..." | opened S24 | Vercel AGENTS.md vs skills write-up not opened (UNKNOWN)
S12 | WebSearch "Anthropic multi-agent research system 15x tokens" | opened S25 | none
S13 | WebSearch "smoke test before full regression suite" | opened S27,S28 | none
S14 | Also saved and read: S11 Claude Code subagents doc, S12 Claude Code best practices doc | opened | none
NOT SEARCHED / no counter found: a source saying a fixed cap of exactly 3 repair rounds is wrong; a source comparing one merged multi-mode skill against split skills head to head.

## Quotes
Q1 S1 "Keep the `SKILL.md` body under 500 lines for optimal performance."
Q2 S1 "Maximum 1,024 characters"
Q3 S2 "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing to reduce context usage"
Q4 S3 "this list uses at most 2% of the model's context window, or 8,000 characters when the context window is unknown"
Q5 S3 "Codex shortens skill descriptions first"
Q6 S24 "focused procedural guidance beats exhaustive prose"
Q7 S24 "suggesting excess content creates overhead or conflicting guidance"
Q8 S24 "Comprehensive 5 39.3% 40.0% +0.7"
Q9 S7 "even the best frontier models only achieve 68% accuracy at the max density of 500 instructions"
Q10 S12 "A reviewer that's asked to find problems will always find *something*."
Q11 S10 "CCR is not significantly ahead of context-aware subagent review (SA, 23.8%; p=0.057) or of a single same-session review (SR, 27.1%; p=0.26)"
Q12 S9 "a top-tier cross-model reviewer is not significantly different in F1 from same-model review in a fresh session (CCR), which does not establish equivalence"
Q13 S22 "pairs of models that both err choose the same wrong answer about 60% of the time"
Q14 S4 "self-preference, where an LLM evaluator scores its own outputs higher than others' while human annotators consider them of equal quality"
Q15 S5 "LLMs struggle to self-correct their responses without external feedback, and at times, their performance even degrades after self-correction"
Q16 S8 "MAD often fail to outperform simple single-agent baselines such as Chain-of-Thought and Self-Consistency, even when consuming significantly more inference-time computation"
Q17 S14 "while 56.3% were rejected"
Q18 S13 "12 of 13 CRAs exhibit average signal ratios below 60%"
Q19 S25 "these architectures burn through tokens fast"
Q20 S25 "most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time"
Q21 S6 "At other intelligence levels, ask for subagents explicitly when you want work delegated in parallel."
Q22 S6 "Because each subagent does its own model and tool work, subagent workflows consume more tokens than comparable single-agent runs."
Q23 S6 "Every standalone custom agent file must define:"
Q24 S3 "For repositories, Codex scans `.agents/skills` in every directory from your current working directory up to the repository root."
Q25 S2 "`.claude/skills/<skill-name>/SKILL.md`"
Q26 S2 "Claude Code extends the standard with additional features like [invocation control](#control-who-invokes-a-skill), [subagent execution](#run-skills-in-a-subagent), and [dynamic context injection](#inject-dynamic-context)."
Q27 S11 "By default, a subagent can spawn subagents of its own, up to three layers below the main conversation."
Q28 S27 "serve to short-circuit additional and more expensive testing"
Q29 S15 "You see that defining the stages of your deployment pipeline is not driven by the types of tests but rather by their speed and scope."
Q30 S16 "Finding the root cause for a failing end-to-end test is painful and can take a long time."
Q31 S16 "End-to-end tests were flaky at times."
Q32 S12 "That catches the kind of problem that tests and typechecks miss."
Q33 S21 "the marginal improvement naturally decreases with more iterations"
Q34 S21 "The performance may not always monotonically increase with iterations"
Q35 S12 "Whichever option you use, ask Claude for *evidence*: the command it ran and its output, or the screenshot."
Q36 S20 "performance can degrade significantly when changing the position of relevant information"
Q37 S26 "LLM-Debate gains 9.67 points on HumanEval but loses 1.96 points in pooled accuracy while consuming 1.39 times the tokens of Core"

## Claims
C1 FACT [Q1, Q2, Q3, Q4, Q5]: Both hosts publish limits that a big merged skill must live inside: Claude's SKILL.md body under 500 lines and description 1,024 characters (1,536 combined in Claude Code listing); Codex lists skills inside a 2% context / 8,000 character budget and shortens descriptions first. An 8-step protocol with step modes is fine under these limits only if the body stays small and the description is written for a trigger; the limits do not forbid one skill.
C2 FACT [Q6, Q7, Q8]: SkillsBench (v4) reports exhaustive documentation helps almost nothing (+0.7 pp, only 5 tasks in that bucket) while compact or standard-length skills help +19.0 and +21.5 pp. It measures skill length and the number of skills attached per task, not one merged skill against several split ones, so it supports "keep it short" and does not by itself show merging is wrong.
C3 FACT [Q9, Q36]: Instruction-following studies show degradation with load and position, but IFScale measures 500 keyword instructions in a report-writing task and the position study measures retrieval, so neither tests an 8-step protocol; they are indirect.
C4 FACT [Q10, Q35]: Anthropic's own Claude Code guide warns that a reviewer asked to find problems always finds something, and says to ask for evidence (the command and its output); this supports a refute-each-finding stage and the evidence-in-report rule, but it also warns that fixing every finding adds needless layers.
C5 FACT [Q11, Q12]: A controlled study (30 artifacts, 150 planted errors) found fresh-context review was not significantly ahead of a single same-session review in the updated version, and a top-tier cross-model reviewer was not significantly different from fresh same-model review. Independent helper reviewers on the same model therefore have no proven edge over one careful pass.
C6 FACT [Q13, Q14, Q15]: Models that both err pick the same wrong answer about 60% of the time on one leaderboard; LLM judges favor their own outputs; and models struggle to self-correct without external feedback. All three say same-model reviewers share the author's blind spots; the supporting claim to use is the last, because it is about external feedback and step 5 supplies that.
C7 FACT [Q16, Q37, Q19, Q22]: Several-agent setups often do not beat a single agent at matched compute and cost more tokens (about 15x chat at Anthropic; 1.39x and 4.34x single-agent in one benchmark). Codex docs also say subagent runs cost more tokens.
C8 FACT [Q17, Q18]: In two empirical studies of AI code review agents, 56.3% of CodeRabbit comments were rejected, mostly as false positives, redundant or out of scope, and 12 of 13 review agents averaged under 60% signal. Those agents are general PR reviewers, not refuters of an existing finding list, so they do not test step 6's design.
C9 FACT [Q20]: Anthropic says most coding tasks have fewer truly parallelizable parts than research and that agents are not yet great at coordinating and delegating in real time. This weakens step 6 for code work.
C10 FACT [Q21, Q22, Q23, Q24, Q25]: Codex and Claude Code differ in the files: skills sit in .agents/skills for Codex and .claude/skills for Claude Code; custom subagents are TOML with name, description and developer_instructions in Codex; Codex at most levels needs subagents asked for explicitly.
C11 FACT [Q26, Q27]: Claude Code adds fields beyond the open standard (invocation control, subagent execution, context injection) and lets subagents spawn subagents to three layers; so one protocol identical in both would have to avoid those extensions, and step 6's helper-spawn wording cannot rely on automatic spawning in Codex.
C12 FACT [Q29, Q28]: Fowler says pipelines are ordered by speed and scope so fast checks come first, which supports your step 4 before step 5. Google's SRE book describes smoke tests (a simple run of the real system) as a way to short-circuit additional and more expensive testing, which is the opposite order: run the real program briefly first.
C13 FACT [Q30, Q31]: Google's testing team reports end-to-end tests were flaky and failures were hard to root-cause; step 5 letting a real-surface run decide PASS puts the decision on the least stable kind of check.
C14 FACT [Q32, Q35]: Claude Code's guide says its /verify (build and run the app) catches problems tests and typechecks miss, which supports step 5 deciding PASS.
C15 FACT [Q33, Q34]: Self-Refine reports diminishing returns with more iterations and non-monotonic quality; it ran 3 or so iterations on its tasks. That fits a small cap but does not show 3 is the right number; the paper uses its own task settings, and quality can move up and down.
C16 UNKNOWN []: No source found that proves a cap of exactly 3 repair rounds is wrong or right for a PASS/FAIL repair loop that reruns tests; the search summaries about a fourth iteration hurting (FAIR-RAG) were not found in the saved page text.
C17 UNKNOWN []: No source found that compares one merged multi-mode skill with several split skills on the same task; Vercel's AGENTS.md-vs-skills write-up was not opened.
C18 UNKNOWN []: Whether the Codex $skill and Claude /skill invocation both honor an 8-step order with SKIP/PASS/FAIL/BLOCKED output was not tested; no run was made in either tool.
