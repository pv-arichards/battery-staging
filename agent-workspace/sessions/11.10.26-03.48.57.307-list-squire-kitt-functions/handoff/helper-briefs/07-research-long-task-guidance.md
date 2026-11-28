Sent 2026-11-10 16:53:38 local (21:53:38 UTC) | model: sonnet | effort: high | agent type: general-purpose | agent id: ad752f1d5e67bbb6c | finished flag in its meta file: True

Web research with saved proof. Your training memory is NOT a source: state only what a page you opened this session says, with an exact quote and its link.

First, read in full the local instruction file for how research must be done here, and follow its steps (saving each page raw, matching each quote to the saved copy, the research record): find it with
find /Users/andre.richardson/.claude/skills /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills -maxdepth 2 -path "*jx-research*" -name SKILL.md
If its scripts or steps cannot be run, say exactly which and why at the top of your notes, and still save every page you rely on as a raw file under /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/sources/ .

Question: What does Anthropic's OFFICIAL guidance (docs.claude.com / platform.claude.com / code.claude.com / anthropic.com engineering posts; nothing else counts as official) say an AI coding agent (Claude Code) and the person directing it should do so that, on a long, complex, multi-step task, the agent (1) follows all of the standing instructions it was given instead of dropping some, (2) does not call work finished before it is correct and checked, (3) keeps track of state across a long session and across a restart, and (4) uses helpers (subagents) and separate reviewers well?

Key questions, each answered with exact quotes and links:
- What do the Claude Code docs say about how well long instruction files (CLAUDE.md, memory) are followed, and how to write them so they are followed (length, specificity, emphasis)? Is there any stated size guidance?
- What do the docs say about hooks as a way to enforce a rule every time rather than relying on the model remembering (for example the hooks guide's own wording on this)?
- What do Anthropic's prompting best-practice pages for current Claude models say about long-horizon tasks, state tracking (files, tests, git, progress notes), verification, "test-first", and not over-claiming completion?
- What do the docs or engineering posts say about plan-then-act, about giving the agent a way to verify its own work (tests, screenshots, checklists), and about using a separate fresh-context agent to review?
- What do the docs say about subagents: when to use them, context isolation, what they return, model choice?
- What does Anthropic say about context limits and compaction harming rule-following ("context rot" or similar), and what to do about it?
- What does Anthropic say about checklists / todo tools / task lists for long tasks?
- Any official wording on the agent stopping early or "declaring victory" and the fix for it.
Also search for a counter-source: any official Anthropic wording that says more instructions or more review rounds make results WORSE (for example warnings about over-long CLAUDE.md files or over-prompting). Quote it.

Constraints: today is 2026-11-10; prefer the current pages; give each page's last-updated date if shown. If a page cannot be fetched, say so and what you tried. Mark anything reasoned rather than read as "(inferred)". Plain, nontechnical words in your own sentences. Do not put any personal names, emails or project names from this machine into web requests.

Save notes to /Users/andre.richardson/Documents/jackson-richards/research_notes/KITT deck handoff status/anthropic_long_task_guidance.md
End your final message with a "Not done" list: every question above you could not answer from an opened official page, and why.
