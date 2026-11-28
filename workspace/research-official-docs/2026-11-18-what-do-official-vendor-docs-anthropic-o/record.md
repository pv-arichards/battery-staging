# Research record
QUESTION: What do official vendor docs (Anthropic, OpenAI) say about how an AI coding agent should verify its own work before claiming done, in what order; and where skills must live and how invoked in Claude Code vs Codex
SUCCESS: Exact quotes with URLs on verification steps/order from Claude Code best practices, skills, subagents, Building effective agents, skill authoring best practices, Codex AGENTS.md/skills/review docs; skill location and invocation rules for both tools; explicit statement of what docs do not say
STARTED: 2026-11-18T05:27:51
MODE: Thorough, run in the main (helper) agent; no jx-researcher used.

## Sources (ids from sources.json)
S1 https://code.claude.com/docs/en/best-practices.md
S2 https://code.claude.com/docs/en/skills.md
S3 https://code.claude.com/docs/en/sub-agents.md
S4 https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md
S5 https://www.anthropic.com/engineering/building-effective-agents
S6 https://developers.openai.com/codex/guides/agents-md
S7 https://developers.openai.com/codex/skills
S8 https://developers.openai.com/codex/cloud/code-review
S9 https://developers.openai.com/codex/learn/best-practices
S10 https://developers.openai.com/codex/prompting (saved, not quoted)
S11 https://developers.openai.com/codex/cli/features (saved, not quoted; text view showed no usable review passage)
S12 https://developers.openai.com/codex/cli/slash-commands (saved; only lists /review by name, no description read)
S13 https://code.claude.com/docs/en/hooks-guide.md
S14 https://code.claude.com/docs/en/memory.md

## Plan
Subquestions: (a) Anthropic verification steps/order; (b) OpenAI verification steps/order; (c) skill location + invocation, Claude Code vs Codex; (d) what docs do not say. Rival answer to test: "the vendors say nothing about order" (checked below, C40-C44). Counter-search: looked for any page stating one shared skill folder works in both tools (S2 and S7 searched for ".agents" / ".claude"; see C30-C31). Stop on dry round. Cost: one round plus a follow-up round; 14 pages saved.

## Search log
(query | date | opened | blocked | stopped)
- Anthropic Claude Code best practices, skills, sub-agents, memory, hooks-guide | 2026-11-18 | opened all | none blocked |
- Anthropic skill authoring best practices, Building effective agents | 2026-11-18 | opened both | none blocked |
- OpenAI Codex agents-md, skills, cloud/code-review, learn/best-practices, prompting, cli/features, cli/slash-commands | 2026-11-18 | opened all 7 (HTML pages; text read through a tag-stripped copy in scratch) | none blocked |
- grep ".agents" and "AGENTS.md" in S1, S2 (Claude skills/best practices) | 2026-11-18 | no ".agents/skills" mention found in S2 | |
- Not tried: Codex hooks page, Codex "execution plans" guide, agentskills.io, Anthropic engineering posts on long-running agents, platform.claude.com agent-skills overview.

## Quotes
Q1 S1 "If you give it something that comes back pass or fail, Claude can close that loop itself."
Q2 S1 "It makes the change, runs the check, and if something broke it reads the output and fixes it before running the check again."
Q3 S1 "on its own tells you very little, and reading the output is faster than rerunning the check yourself."
Q4 S1 "This one is enforced by Claude Code (the harness), so the turn doesn't end until the typecheck passes"
Q5 S1 "works most of the time, not every time."
Q6 S1 "reviews the diff in a fresh subagent that never saw your conversation. It isn't swayed by the reasoning that produced the code."
Q7 S1 "which has Claude build and run the app and look at the result. That catches the kind of problem that tests and typechecks miss."
Q8 S1 "Does it know what done looks like? A goal condition, a spec file, or a failing test it has to turn green."
Q9 S1 "Before a run goes unattended, make sure it knows what done looks like, can check its own work, and can only touch what it should."
Q10 S1 "start a fresh session to build from it, so the build begins with a clean context and a written definition of done."
Q11 S1 "A second session is also the easiest independent reviewer you can get."
Q12 S1 "Claude said it was done and it wasn't quite, usually because it had no way to check its own work."
Q13 S1 "Now it's a reviewer that can't edit anything, and that limit is enforced by Claude Code rather than requested in a prompt."
Q14 S1 "Claude stops when the work looks done."
Q15 S1 "and then a person approving the merge, the deploy, or anything else you can't take back."
Q16 S13 "This example verifies that tests pass before allowing Claude to stop:"
Q17 S13 "agent hooks spawn a subagent that can read files, search code, and use other tools to verify conditions before returning a decision."
Q20 S2 "open standard, which works across multiple AI tools."
Q21 S2 line 163 "~/.claude/skills/<skill-name>/SKILL.md"
Q22 S2 line 164 ".claude/skills/<skill-name>/SKILL.md"
Q23 S2 "helps Claude decide when to load the skill automatically."
Q24 S2 "to prevent Claude from automatically loading this skill. Use for workflows you want to trigger manually with"
Q25 S2 "Build and run your app to confirm a code change does what it should, without falling back to tests or type checks"
Q26 S2 "can be a symlink to a directory elsewhere on disk."
Q27 S2 "Claude Code picks up the change within the current session, without a restart."
Q28 S2 "Enterprise over personal, and personal over project."
Q29 S2 "Claude Code accepts every field in the table above."
Q30 S14 "so a repository already set up for other coding agents works without adding a"
Q31 S14 "directly requires Claude Code v2.1.277 or later."
Q32 S3 "Each subagent runs in its own context window with a custom system prompt, specific tool access, and independent permissions."
Q33 S3 "are ideal for subagents specific to a codebase."
Q34 S3 "are personal subagents available in all your projects."
Q40 S4 "Run validator → fix errors → repeat"
Q41 S4 "Clear steps prevent Claude from skipping critical validation."
Q42 S4 "Only proceed when validation passes"
Q43 S4 "Create evaluations BEFORE writing extensive documentation."
Q44 S4 "Test your Skill with all the models you plan to use it with."
Q45 S4 "Scripts provide objective verification."
Q46 S4 "There is not currently a built-in way to run these evaluations."
Q50 S5 "from the environment at each step (such as tool call results or code execution) to assess its progress."
Q51 S5 "Code solutions are verifiable through automated tests"
Q52 S5 "Agents can iterate on solutions using test results as feedback"
Q53 S5 "whereas automated testing helps verify functionality, human review remains crucial for ensuring solutions align with broader system requirements."
Q54 S5 "This workflow is particularly effective when we have clear evaluation criteria, and when iterative refinement provides measurable value."
Q55 S5 "We recommend extensive testing in sandboxed environments, along with the appropriate guardrails."
Q60 S9 "Ask it to create tests when needed, run the relevant checks, confirm the result, and review the work before you accept it."
Q61 S9 "That guidance can come from either the prompt or AGENTS.md"
Q62 S9 "Writing or updating tests for the change"
Q63 S9 "Running the right test suites"
Q64 S9 "Confirming the final behavior matches the request"
Q65 S9 "Reviewing the diff for bugs, regressions, or risky patterns"
Q66 S9 "What done means and how to verify work"
Q67 S9 "Review uncommitted changes"
Q70 S6 "Codex reads AGENTS.md files before doing any work."
Q71 S6 "Files closer to your current directory override earlier guidance because they appear later in the combined prompt."
Q72 S6 "Codex includes at most one file per directory."
Q73 S6 "Filenames not on this list are ignored for instruction discovery."
Q74 S6 "Keep rules concise, explain the behavior to flag and any safe path or exception, and reserve formatting and lint checks for CI."
Q80 S7 "Skills build on the open agent skills standard"
Q81 S7 "A skill is a directory with a SKILL.md file plus optional scripts and references."
Q82 S7 "Explicit invocation: Include the skill directly in your prompt."
Q83 S7 "Implicit invocation: ChatGPT or Codex can choose a skill when your task matches the skill description."
Q84 S7 "Codex scans .agents/skills in every directory from your current working directory up to the repository root."
Q85 S7 "$HOME/.agents/skills"
Q86 S7 "Codex supports symlinked skill folders and follows the symlink target when scanning these locations."
Q87 S7 "Codex detects skill changes automatically."
Q88 S7 "Test prompts against the skill description to confirm the right trigger behavior."
Q90 S8 "Codex searches your repository for AGENTS.md files and follows the applicable code review rules."
Q91 S8 "Keep formatting, lint, and other deterministic checks out of review rules."
Q92 S8 "Code review rules guide Codex;"
Q93 S8 "Codex reviews the pull request diff, follows your repository guidance, and posts a standard GitHub code review focused on serious issues."

## Claims
C1 FACT [Q14, Q12]: Anthropic's Claude Code best-practices page says an agent that has nothing to run will treat "looks done" as done, and names missing self-checks as the usual reason a "done" claim was wrong.
C2 FACT [Q1, Q2]: Anthropic gives this order for a check loop: make the change, run a pass/fail check, read the output, fix, run the check again.
C3 FACT [Q3]: Anthropic says to ask for evidence (command run and its output, or a screenshot), because a bare "all tests pass" says little.
C4 FACT [Q5, Q4]: Anthropic says a written rule in CLAUDE.md is followed most of the time, not every time, and that a Stop hook is enforced by the harness so the turn does not end until the check passes.
C5 FACT [Q6, Q11, Q13]: Anthropic recommends review by something that did not write the code: a fresh subagent via /code-review, a second session, or a read-only reviewer subagent whose tool limit is enforced by Claude Code.
C6 FACT [Q7, Q25]: Anthropic says to run /verify after the agent says it is done; it builds and runs the app and catches what tests and type checks miss.
C7 FACT [Q10]: Anthropic says to build from a written spec in a fresh session so the build starts with a written definition of done; the spec is the file the reviewer is later pointed at.
C8 FACT [Q9, Q8, Q15]: Anthropic's pre-flight questions for unattended runs: know what done looks like, be able to check its own work, limit what it can touch, then a person signs off on the result (the merge or deploy).
C9 FACT [Q16, Q17]: Anthropic's hooks guide shows a Stop hook of type "agent" that runs the test suite and decides whether the agent may stop.
C10 FACT [Q40, Q42, Q41]: Anthropic's skill-authoring guide recommends a validate, fix, repeat loop, proceeding only when validation passes, and says clear steps keep the agent from skipping validation.
C11 FACT [Q45, Q43, Q44]: Anthropic's skill-authoring guide says scripts give objective verification, to write evaluations before extensive documentation, and to test a skill on every model it will be used with.
C12 FACT [Q50, Q51, Q52]: "Building effective agents" says the agent should get ground truth from the environment (tool results, code execution) at each step, and that coding agents suit this because code is verifiable by tests that feed back.
C13 FACT [Q53, Q54, Q55]: "Building effective agents" says automated tests verify function but human review remains crucial for fit to system requirements; recommends sandboxed testing with guardrails; evaluator loops fit when criteria are clear.
C14 FACT [Q32]: Anthropic subagents docs say each subagent has its own context window, tools and permissions.
C20 FACT [Q60, Q61]: OpenAI's Codex best-practices page tells Codex to create tests, run the relevant checks, confirm the result and review the work before the user accepts it, and says that guidance can live in the prompt or AGENTS.md.
C21 FACT [Q62, Q63, Q64, Q65]: OpenAI lists the loop contents in this order: write or update tests, run the right test suites, lint/format/type checks (item text not quoted), confirm final behavior matches the request, review the diff for bugs and regressions.
C22 FACT [Q66]: OpenAI says a good AGENTS.md covers "what done means and how to verify work".
C23 FACT [Q67]: OpenAI's /review lists review modes including review of uncommitted changes (the page lists base branch, uncommitted changes, a commit, custom instructions).
C24 FACT [Q90, Q93, Q91, Q92, Q74]: OpenAI's Codex GitHub code review reads AGENTS.md review rules, reviews the PR diff, leaves mechanical checks to CI, and says its rules do not replace tests, branch protections or approvals.
C30 FACT [Q21, Q22, Q28, Q26, Q27]: Claude Code loads personal skills from ~/.claude/skills/<name>/SKILL.md and project skills from .claude/skills/<name>/SKILL.md; personal beats project on a name clash; symlinked skill folders are read; changes are picked up in-session.
C31 FACT [Q84, Q85, Q86, Q87]: Codex scans .agents/skills from the working directory up to the repo root, and $HOME/.agents/skills for the user; it follows symlinks and detects changes automatically.
C32 FACT [Q23, Q24, Q82, Q83]: Claude Code invokes a skill by /skill-name or automatically from its description; disable-model-invocation: true stops automatic loading. Codex invokes by /skills or $ mention (explicit) or by description match (implicit).
C33 FACT [Q20, Q80, Q81, Q29]: Both vendors say their skills build on the open Agent Skills standard; Codex says a skill is a directory with SKILL.md that must carry name and description; Claude Code accepts every documented field and ignores unknown ones.
C34 FACT [Q70, Q71, Q72]: Codex reads AGENTS.md before work, nearer files override earlier ones, one file per directory.
C35 FACT [Q30, Q31]: Claude Code can read AGENTS.md as project instructions (v2.1.277 or later), but per the memory page it reads only CLAUDE.md files if both exist.
C40 UNKNOWN []: Neither vendor's pages I read give one fixed, numbered sequence "verify step 1, 2, 3" for an agent before saying done. The order is spread across pages (C2, C6, C21). Source of this judgement: absence across the 14 saved pages; not a quote.
C41 UNKNOWN []: Neither Claude Code's skills page (S2) nor Codex's skills page (S7) says the other tool's skill folder (.claude/skills vs .agents/skills) is read by the other tool. A grep of S2 for ".agents" found nothing; S7 lists only .agents/skills and /etc/codex/skills locations. Not established: whether a symlink between the two folders works in practice (no test run).
C42 UNKNOWN []: Whether Codex has a stop-time hook equivalent to Claude Code's Stop hook was not checked (Codex hooks page not opened).
C43 UNKNOWN []: Codex page S9 text for the "run lint, formatting or type checks" list item and the full /review menu were read only through a stripped-tag view; the review-menu wording was not read in the CLI reference (S12 only names /review).
C44 UNKNOWN []: No page said a model should state "not verified" when a check cannot be run; the closest is evidence-asking (C3). Not found in pages read.
