# Measured evidence for memory-first retrieval and learning from logged mistakes in LLM agents

Researcher P2. Today 2026-10-07. Every external page below was opened this session via WebFetch (a small model summarizes the page; quotes are kept to short phrases). Labels: [Sourced] = opened this session; [Inference] = my reasoning from named sources; [Judgment] = opinion; [Unverified] = seen only in a search snippet or remembered, not opened.

Read-me-first corrections to the brief (all IDs and numbers were checked by opening the source):
- All ten arXiv IDs in the brief are correct (2504.19413 Mem0; 2303.11366 Reflexion; 2305.16291 Voyager; 2409.07429 AWM; 2308.10144 ExpeL; 2304.03442 Generative Agents; 2310.08560 MemGPT; 2310.01798 Huang; 2602.11988 Gloaguen; 2601.20404 Lulla). No ID was wrong.
- Gloaguen claim CONFIRMED (with detail below). Lulla claim CONFIRMED on the numbers, but the paper says "associated with", not "cut", and the 16.6% is output tokens only, on one agent, 124 small PRs.
- The Anthropic 39% / 29% / 84% figures come from internal evaluations with no defined baseline and no sample sizes. They cannot be cited as general token savings from "check memory first."
- Search-snippet claims I could NOT confirm by opening the source are marked [Unverified] (e.g. "hooks 100% compliance", "Xiong 10% gain").

## (a) Does consulting stored memory before re-researching improve accuracy or cut tokens/cost?

### Takeaway
Measured gains exist, but none measures the exact thing Andre wants (a cache of researched topics/URLs/troubleshooting checked before web research). The nearest measurements are (1) Mem0's retrieval-vs-full-context token and latency cuts on a chat-memory benchmark, with a lower accuracy than full context, by vendor authors; (2) reusable-workflow memory (AWM) and skill libraries (Voyager), which raise success and cut steps on web/Minecraft tasks; (3) Anthropic's internal numbers, which are undefined-baseline. Cite token savings only with those scopes attached.

### Cited Findings
- Anthropic announcement, 29 Sep 2025, no byline: "combining the memory tool with context editing improved performance by 39% over baseline"; "Context editing alone delivered a 29% improvement"; in a 100-turn web search evaluation context editing cut tokens "by 84%". The 39%/29% come from "an internal evaluation set for agentic search". The page does not define the baseline, give sample sizes, or say whether 39/29 and 84 come from the same eval. [Sourced] — [P2-1](https://claude.com/blog/context-management) (the old URL https://www.anthropic.com/news/context-management redirects here with a 308)
- Memory tool docs: "Claude automatically checks its memory directory before starting a task"; the API auto-adds a system-prompt line "IMPORTANT: ALWAYS VIEW YOUR MEMORY DIRECTORY BEFORE DOING ANYTHING ELSE." and "ASSUME INTERRUPTION". The docs state a design purpose ("just-in-time context retrieval") and give no accuracy or token benchmark. [Sourced] — [P2-2](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- Memory tool docs also say the memory-first behavior is a system-prompt instruction, not a guarantee, and "Claude usually refuses to write sensitive information to memory files. For stronger guarantees, add validation" in your handler. [Sourced] — [P2-2](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- Context editing docs: "context is a finite resource with diminishing returns, and irrelevant content degrades model focus"; token example 70,000 to 25,000 is an illustration, "not a benchmark"; tool-result clearing "Invalidates cached prompt prefixes"; in beta. [Sourced] — [P2-3](https://platform.claude.com/docs/en/build-with-claude/context-editing)
- Mem0 paper (Chhikara, Khant, Aryan, Singh, Yadav; submitted 28 Apr 2025; the HTML lists only the contact research@mem0.ai, i.e. the Mem0 company, so vendor-authored). Abstract claims: 26% relative gain in LLM-as-Judge over OpenAI memory, 91% lower p95 latency and more than 90% token cost savings versus full-context, on LOCOMO. [Sourced] — [P2-4](https://arxiv.org/abs/2504.19413)
- Mem0 Table 2 (overall J): Full-context 72.90, Mem0g 68.44, Mem0 66.88, Zep 65.99, best RAG 60.97, LangMem 58.10, OpenAI 52.90, A-Mem 48.38. So full context scored HIGHER than every memory method; the saving is in cost, not accuracy. Tokens retrieved per query: Mem0 1,764 vs full-context 26,031. p95 total latency: Mem0 1.440 s vs full-context 17.117 s. Authors ran Mem0, RAG, full-context, LangMem (adapted), Zep (platform) and OpenAI (manually ingested) themselves; only A-Mem was re-run from prior work; adversarial question category excluded. [Sourced] — [P2-5](https://arxiv.org/html/2504.19413)
- Dispute over those numbers: Letta (a competing vendor) reports a filesystem agent (grep/search/open tools over the transcript file, gpt-4o-mini) scored 74.0% on LoCoMo vs the 68.5% Mem0 reported for its best graph variant, and says the benchmark "may not be very meaningful". [Sourced] — [P2-21](https://www.letta.com/blog/benchmarking-ai-agent-memory) (dated 12 Aug 2025, vendor-authored)
- Secondary reports (search snippets, not opened at the primary source) say Zep disputed how Mem0 ran Zep and Mem0 disputed Zep's earlier 84% figure; current vendor-published LoCoMo scores differ by configuration. [Unverified] — [P2-22](https://www.beri.net/article/zep-vs-mem0-vs-postgres-agent-memory-store-buy-last-2026) (search result only)
- Agent Workflow Memory (Wang, Mao, Fried, Neubig): reusable workflows induced from past successful trajectories. WebArena (GPT-4): AWM 35.5 success rate, 5.9 steps vs BrowserGym (accessibility tree only) 15.0 SR, 7.9 steps and AutoEval 20.2 SR, 46.7 steps; paper states +51.1% relative over the top published autonomous method. Mind2Web cross-task step SR 45.1 vs MindAct 36.2 (+24.6% relative). [Sourced] — [P2-8](https://arxiv.org/html/2409.07429) and abstract [P2-8a](https://arxiv.org/abs/2409.07429)
- Voyager (Wang et al.): Minecraft, GPT-4. 63 unique items in 160 prompting iterations (3.3x prior best); tech-tree milestones up to 15.3x faster. Iterations to iron tool: Voyager 21±7, without skill library 29±11, AutoGPT 135±103. Without the skill library it "tended to plateau". [Sourced] — [P2-7](https://arxiv.org/html/2305.16291)
- MemGPT (Packer et al.): multi-session chat "deep memory retrieval" accuracy GPT-4 32.1% to 92.5% with MemGPT; GPT-3.5 Turbo 38.7% to 66.9%. Authors note GPT-3.5 underperforms in the MemGPT setup because of weak function calling; MemGPT often stops paging through results before exhausting the database. [Sourced] — [P2-11](https://arxiv.org/html/2310.08560)
- Generative Agents (Park et al.): 25 agents; believability TrueSkill mu: full 29.89, no reflection 26.88, no reflection or planning 25.64, human-authored 22.95, no observation/reflection/planning 21.21; 100 raters. Failure modes: missed memories, embellishment, 6 of 453 (1.3%) hallucinated awareness. This measures believability of simulated behavior, not task success or cost. [Sourced] — [P2-10](https://arxiv.org/html/2304.03442)
- Context-length cost of loading too much: Chroma "Context Rot" (Hong, Troynikov, Huber; 14 Jul 2025): 18 models; performance falls with input length in every experiment; on LongMemEval models did much better with ~300-token focused prompts than ~113k-token full prompts. [Sourced] — [P2-14](https://www.trychroma.com/research/context-rot) (Chroma sells a vector database; vendor-authored)

### Inferences
- [Inference] Mem0's ">90% token savings" (1,764 vs 26,031 tokens per query is 93% fewer, my arithmetic from P2-5) is a comparison against stuffing a whole 26k-token conversation into the prompt, at a cost of about 6 points of J (66.88 vs 72.90). It says nothing about "skip web research because a note exists." Do not cite it as a saving for a research-cache.
- [Inference] The mechanism that is supported by several independent results is selective loading beats loading everything (Chroma focused vs full prompts; Mem0 retrieval vs full context; Anthropic's "just-in-time" framing). The mechanism "an agent that consults memory first is more accurate" is supported for reusable procedures (AWM, Voyager) and for chat-fact recall (MemGPT, Mem0), not for a lookup cache of web facts.
- [Inference] Letta's result suggests a plain-file memory the agent can grep is competitive with specialized memory layers on this benchmark, which is relevant to a markdown vault. It is one vendor's single experiment on one benchmark with a small model.

### Gaps
- No source found that measures "check a cache of previously researched URLs/topics before re-searching" against re-researching (tokens or accuracy). Searches/sources tried this session: Anthropic memory-tool docs and announcement, Mem0 paper, Letta post, AWM/Voyager/MemGPT/ExpeL/Generative Agents papers, a web search for memory-layer disputes. Not searched: semantic-cache literature (e.g. GPTCache), staleness/TTL studies for cached research.
- Anthropic's baseline, sample size and eval definition are not published on the announcement page. A separate research page may exist; not found in the pages opened.
- Mem0's newer pipeline claims (about 91-92% LoCoMo) were seen only in secondary snippets and are vendor claims. [Unverified]

## (b) Does logging mistakes and reflecting on them improve later performance?

### Takeaway
Yes, in settings where there is a usable feedback signal (unit tests, environment reward, success labels). Reflexion, ExpeL and AWM show gains from stored lessons or workflows; the ablations show the gain depends on the signal and on model strength. Without an external signal, see question (c).

### Cited Findings
- Reflexion (Shinn, Cassano, Berman, Gopinath, Narasimhan, Yao): verbal self-reflections stored in an episodic buffer, no weight updates. HumanEval Python pass@1 91.0 vs GPT-4 80.1; ALFWorld 130 of 134 tasks completed (about +22% absolute over 12 trials); HotPotQA about +20%. MBPP Python 77.1 vs GPT-4 80.1 (Reflexion lower). [Sourced] — [P2-6](https://arxiv.org/html/2303.11366), abstract [P2-6a](https://arxiv.org/abs/2303.11366)
- Reflexion's feedback signals: ALFWorld environment success plus a hand-written heuristic and LLM classification; HotPotQA exact-match against ground truth; programming used self-generated unit tests (up to 6) executed by the agent. [Sourced] — [P2-6](https://arxiv.org/html/2303.11366)
- Reflexion ablations: HumanEval Rust (50 hardest) base 0.60, no test generation 0.52, no self-reflection 0.60, full 0.68; with starchat-beta both baseline and Reflexion scored 0.26, "suggesting self-correction is an emergent trait of stronger models" (that phrase is the summarizer's paraphrase of the paper's discussion). [Sourced] — [P2-6](https://arxiv.org/html/2303.11366)
- Reflexion limits stated by authors: depends on the LLM's self-evaluation or heuristics, "no formal guarantee for success"; stuck in local minima; WebShop showed no significant gain over ReAct and runs were stopped after four trials; memory capped at a small window (about 1 to 3 experiences). [Sourced] — [P2-6](https://arxiv.org/html/2303.11366)
- ExpeL (Zhao, Huang, Xu, Lin, Liu, Huang; AAAI-24): gathers experiences, extracts natural-language insights, no weight updates. gpt-3.5-turbo agents, gpt-4 for insight extraction. HotPotQA ReAct 28.0 vs ExpeL 39.0; ALFWorld 40.0 vs 59.0; WebShop mean reward 0.666 vs 0.701. Ablations: insights-only 36% / retrieve-only 31% (HotPotQA), 50% / 55% (ALFWorld). Transfer HotPotQA to FEVER: ReAct 63 vs ExpeL transfer 70. Limits: text-only observations, closed API models, deterministic environments only. The page flagged an internal inconsistency in the ExpeL-vs-Reflexion comparison text, so treat that comparison as unreliable. [Sourced] — [P2-9](https://arxiv.org/html/2308.10144), [P2-9a](https://arxiv.org/abs/2308.10144)
- AWM limits (authors): online induction uses model-predicted trajectories "not always correct"; relies on an LM evaluator to label successes, so evaluator errors propagate into memory; workflows can mislead when pages are dynamic; workflows covered only 0.40 of test steps on Mind2Web cross-task; adding filtered HTML hurt. [Sourced] — [P2-8](https://arxiv.org/html/2409.07429)
- Voyager limits: GPT-4 cost "about 15x" GPT-3.5; self-verification can fail; hallucinated items and API calls; GPT-3.5 instead of GPT-4 for code gave 5.7x fewer unique items; removing self-verification cut item count 73%. [Sourced] — [P2-7](https://arxiv.org/html/2305.16291)
- Memory quality matters (Xiong et al., arXiv 2505.16067; v1 21 May 2025, v2 10 Oct 2025; listed ACL 2026 in search results): agents show an "experience-following property", so stored errors propagate. Table 1 (GPT-4o-mini): add-all vs strict selective addition, RegAgent SR 55.48 vs 70.95, EHRAgent ACC 13.05 vs 38.50, AgentDriver SR 32.32 vs 51.00, CIC-IoT ACC 59.90 vs 85.40. Much of the controlled analysis uses a synthetic task (RegAgent). The "10% average absolute gain" quoted in a search snippet is not in the paper text I read. [Sourced] — [P2-20](https://arxiv.org/html/2505.16067v2), abstract [P2-20a](https://arxiv.org/abs/2505.16067)

### Inferences
- [Inference] A mistake log feeding a mitigation loop is legitimately modeled on Reflexion/ExpeL/AWM only if each logged "mistake" is tied to an external check (test result, hook block, failed command, user correction), as in those papers. All three rely on environment reward, unit tests or success labels.
- [Inference] Xiong's add-all vs selective result is the strongest evidence in this set for curation: naive "log everything" memory lowered performance below a fixed (no-growth) memory in all four tasks (55.48 vs 67.53, 13.05 vs 16.75, 32.32 vs 40.11, 59.90 vs 71.50; Fixed column of Table 1). A vault that stores every lesson unreviewed risks the same.
- [Inference] Benchmarks here are short-horizon tasks (QA, ALFWorld, Minecraft, web nav) not multi-month engineering workflows; effect sizes may not transfer.

### Gaps
- None of these papers measures a hook- or skill-edit loop (turning a logged mistake into a workflow/hook/skill change). Closest is Voyager's executable skill library (code skills verified by execution). Not found as a measured result for hooks or SKILL.md edits.
- Effects of stale or contradictory memories over months not found in the papers opened.

## (c) What Huang et al. 2023 shows and what follows for loops with no external signal

### Takeaway
Intrinsic self-correction (no external feedback) does not help on reasoning tasks and often hurts; the gains reported by Reflexion-style methods depend on oracle labels. A mistake loop that has only the model judging its own mistakes is unsupported by this evidence.

### Cited Findings
- Huang, Chen, Mishra, Zheng, Yu, Song, Zhou: "LLMs struggle to self-correct their responses without external feedback" and may get worse. [Sourced] — [P2-12](https://arxiv.org/html/2310.01798), abstract [P2-12a](https://arxiv.org/abs/2310.01798)
- Without labels, GPT-4 GSM8K 95.5 to 91.5 (round 1) to 89.0 (round 2); GPT-3.5 CommonSenseQA 75.8 to 38.1; GPT-4 HotpotQA 49.0 to 49.0 to 43.0; Llama-2 GSM8K 62.0 to 36.5. [Sourced] — [P2-12](https://arxiv.org/html/2310.01798)
- With oracle labels (stop when ground truth says correct), GPT-3.5 GSM8K 75.9 to 84.3; GPT-4 HotpotQA 49.0 to 59.0. The authors argue Reflexion and RCI gains depend on ground-truth labels: "the improvements vanish when oracle labels are not available" (their statement about prior work). [Sourced] — [P2-12](https://arxiv.org/html/2310.01798)
- Multi-agent debate's gains are mostly consistency across samples: at equal response counts majority voting beat debate (self-consistency 82.5/85.3/88.2 for 3/6/9 vs debate 83.2/83.0 for 6/9 responses, GSM8K). [Sourced] — [P2-12](https://arxiv.org/html/2310.01798)
- Authors' scope limit: the paper focuses on reasoning; self-correction "may work in other domains" (style, safety). Guidance: use external feedback such as code execution, tools or trained verifiers. [Sourced] — [P2-12](https://arxiv.org/html/2310.01798)
- Kamoi et al., TACL 2024 critical survey: no prior work shows successful self-correction from prompted-LLM feedback "except for tasks exceptionally suited"; self-correction works well when reliable external feedback exists; large-scale fine-tuning enables it; bottleneck is feedback generation (the model judging its own errors). [Sourced] — [P2-13](https://arxiv.org/abs/2406.01297)

### Inferences
- [Inference] A logged "mistake" is only trustworthy as a training signal if it comes from something outside the model's own judgment (failed test, blocked hook, tool error, Andre's correction). Self-labeled mistakes carry the Huang failure mode.
- [Inference] This matches Andre's own history in the local files: v0.1 to v0.3 of the guard "graded myself with fixtures I wrote" and called same-model reviews "independent" ([L-3] HANDOFF.md:174; [L-4] SELF-AUDIT.md:6, :11).
- [Inference] Huang tested reasoning on math/QA benchmarks, not coding-agent post-mortems; the transfer to agent mistake logs is a reasoned extension, not a measurement.

### Gaps
- Evidence on self-correction in agentic coding with partial signals (e.g. lint output) not collected here.

## (d) Negative evidence: context rot, Lost in the Middle, and the two context-file studies

### Takeaway
Longer or more loaded context can hurt accuracy and raise cost. The two repo-context-file studies disagree in setting and in direction on cost: Gloaguen finds no reliable success gain and over 20% more cost (LLM-generated files); Lulla finds lower runtime and output tokens on one agent with small PRs. Neither is about memory notes or mistake logs.

### Cited Findings
- Lost in the Middle (Liu, Lin, Hewitt, Paranjape, Bevilacqua, Petroni, Liang; TACL 2023; arXiv 2307.03172): on multi-document QA and key-value retrieval, performance drops when relevant information is in the middle of the input; abstract reports no numeric figures. [Sourced] — [P2-15](https://arxiv.org/abs/2307.03172)
- Context Rot (Chroma, Hong/Troynikov/Huber, 14 Jul 2025): 18 models incl. Claude, GPT-4.1, Gemini 2.5, Qwen3; performance declines with input length in every experiment; distractors hurt even singly; shuffled haystacks beat logically structured ones. Authors' limits: mechanism not explained, only two haystack topics, tasks deliberately simple. [Sourced] — [P2-14](https://www.trychroma.com/research/context-rot)
- Gloaguen, Mündler, Müller, Raychev, Vechev, "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?" (submitted 12 Feb 2026; page shows v3 revised 29 Sep 2026). Abstract: context files "does not generally improve task success rates, while increasing inference cost by over 20%". CONFIRMED. [Sourced] — [P2-16](https://arxiv.org/abs/2602.11988)
- Gloaguen detail (HTML v3): SWE-bench Lite 300 tasks, 11 repos, and CTXbench 138 instances, 12 repos with developer-committed files; agents Claude Code (Sonnet-4.5), Codex (GPT-5.2, GPT-5.1 mini), Qwen Code (Qwen3-30b-coder). LLM-generated files: resolution rate about -0.5% (SWE-bench) and -2% (CTXbench), not significant (p = 87%, 37%); cost +20% and +23%; steps +2.45 and +3.92. Developer-written files: +2.4% (p = 21%, not significant), cost up to +19%. Their conclusion: omit LLM-generated context files "for the time being"; developer files should hold only requirements not in the README. Python only. The fetch flagged an inconsistency between the introduction's 7% margin and Section 4.2 for developer vs LLM-generated, so the exact margin is [Unverified]. I could not read v1 (PDF not decodable) so which version carries which numbers is [Unverified]. [Sourced] — [P2-16a](https://arxiv.org/html/2602.11988)
- Lulla, Mohsenimofidi, Galster, Zhang, Baltes, Treude, "On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents" (28 Jan 2026; v2 30 Mar 2026): 10 repos, 124 PRs; median wall-clock 98.57 s to 70.34 s (-28.64%); median output tokens 2,925 to 2,440 (-16.58%); mean output -20.08%; mean input tokens -9.73%, but median input +3.41% and median total tokens slightly higher; only wall-clock and output tokens were significant (Wilcoxon, p < 0.05). CONFIRMED on numbers. [Sourced] — [P2-17](https://arxiv.org/abs/2601.20404), [P2-17a](https://arxiv.org/html/2601.20404)
- Lulla qualifications from the paper: one agent (OpenAI Codex CLI, gpt-5.2-codex); PRs under 100 changed lines and at most 5 files; task text generated by an LLM from the diff; "comparable task completion" is not backed by a quantitative correctness metric (authors manually checked 50 tasks for non-trivial output, "not a full correctness evaluation"); no repeated runs described; mechanism speculative. The abstract wording is "associated with". [Sourced] — [P2-17a](https://arxiv.org/html/2601.20404)

### Inferences
- [Inference] The two studies are compatible: Lulla measures efficiency (time, output tokens) with correctness unmeasured; Gloaguen measures resolution rate and total cost. Neither supports "a bigger instruction/memory file raises accuracy". Cite Lulla's 28.6%/16.6% only as "median runtime / median output tokens, one agent, 124 small PRs, association".
- [Inference] Gloaguen's finding that agents follow context-file instructions (leading to more testing and exploration) bears on Andre's design: loaded memory does change behavior and can add cost without raising success.
- [Judgment] Keep any always-loaded memory/lesson file small and specific; load details on demand.

### Gaps
- Gloaguen v1 vs v3 numeric differences not checked (PDF unreadable).
- Chroma and Lost-in-the-Middle test long raw inputs, not curated memory notes; direct evidence on notes-in-context is not in these sources.

## (e) What Claude Code documentation says about hooks (deterministic) vs CLAUDE.md (advisory)

### Takeaway
Anthropic's own docs state it directly: CLAUDE.md is context, "no guarantee of strict compliance"; hooks give "deterministic control" and PreToolUse deny blocks even in bypass mode. A written "guard" sentence in CLAUDE.md or a skill is therefore an instruction, not enforcement.

### Cited Findings
- Memory docs: both CLAUDE.md and auto memory "are loaded at the start of every conversation. Claude treats them as context, not enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead." [Sourced] — [P2-18](https://code.claude.com/docs/en/memory) (page line 24 in the saved fetch)
- Memory docs: "CLAUDE.md content is delivered as a user message after the system prompt... Claude reads it and tries to follow it, but there's no guarantee of strict compliance, especially for vague or conflicting instructions." [Sourced] — [P2-18](https://code.claude.com/docs/en/memory) (saved fetch line 578)
- Memory docs: "If the instruction is something that must run at a specific point, such as before every commit or after each file edit, write it as a hook instead. Hooks execute as shell commands at fixed lifecycle events and apply regardless of what Claude decides to do." [Sourced] — [P2-18](https://code.claude.com/docs/en/memory) (saved fetch line 589)
- Memory docs, managed settings: "Settings rules are enforced by the client regardless of what Claude decides to do. CLAUDE.md instructions shape Claude's behavior but are not a hard enforcement layer." [Sourced] — [P2-18](https://code.claude.com/docs/en/memory) (saved fetch line 326)
- Hooks guide: "Hooks are user-defined shell commands... which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them." [Sourced] — [P2-19](https://code.claude.com/docs/en/hooks-guide) (saved fetch line 9)
- Hooks guide: "A hook that returns permissionDecision: "deny" blocks the tool even in bypassPermissions mode or with --dangerously-skip-permissions. This lets you enforce policy that users can't bypass by changing their permission mode." [Sourced] — [P2-19](https://code.claude.com/docs/en/hooks-guide) (saved fetch line 965)
- Hooks guide limits: exit 2 blocks only on events that can be blocked ("Some events can't be blocked: for SessionStart and others, exit 2 shows stderr to the user and execution continues"); the Bash `if` filter is "best-effort, use the permission system rather than a hook to enforce a hard allow or deny"; a Stop hook is overridden after eight consecutive blocks by default; prompt/agent hooks use a model and are for "decisions that require judgment rather than deterministic rules". [Sourced] — [P2-19](https://code.claude.com/docs/en/hooks-guide) (saved fetch lines 607, 817, 1008, 845)
- Memory-tool docs: the "ALWAYS VIEW YOUR MEMORY DIRECTORY BEFORE DOING ANYTHING ELSE" line is a prompt instruction auto-added to the system prompt, so memory-first behavior in the API memory tool is itself advisory. [Sourced] — [P2-2](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
- Auto memory: first 200 lines or 25KB of MEMORY.md load at session start; "machine-local". [Sourced] — [P2-18](https://code.claude.com/docs/en/memory) (saved fetch lines 31, 540, 546)

### Inferences
- [Inference] To make "check memory first" deterministic in Claude Code, a hook has to do the retrieval or block until it happened (e.g. SessionStart or UserPromptSubmit hook injecting matched notes via additionalContext; PreToolUse deny on a web fetch until the cache was consulted). A sentence telling the model to check memory is advisory by Anthropic's own wording.
- [Inference] Even a hook only forces the action it can observe: Andre's own checks show hooks can fail open (Question (g)).

### Gaps
- I did not open the hooks reference page itself (only the guide and memory pages); event-by-event blockability table not reproduced here.

## (f) Evidence on enforcement of agent rules by hooks, tests or gates vs prompt instructions in practice

### Takeaway
Direct, controlled head-to-head evidence is thin. The one quantitative comparison found is a single-author preprint where executable checks with in-loop feedback beat prompt-only on the author's own oracle. Instruction-file structure studies show prompt compliance is imperfect and not fixed by reformatting. Several practitioner numbers for "hooks = 100%" are unsupported.

### Cited Findings
- ContextCov (Sharma, arXiv 2603.00822; v1 28 Feb 2026, v2 4 May 2026; single author): converts agent instruction files into executable checks (Tree-sitter source checks, PATH-based shell shims for commands, NetworkX architecture checks, an LLM-judge for semantic checks that returns warnings). SWE-bench Lite, 300 tasks, coding agent GPT-5.2 in OpenCode: clean-patch compliance ContextCov 88.3% (265/300), vanilla 67.0% (201/300), LLM reflection 50.3% (151/300); harness resolution 57.3% / 53.0% / 52.3%. Compliance = zero actionable violations; the oracle is applied post-hoc to the baselines. No repeated runs described. The paper does not use Claude Code hooks and I did not find them mentioned; one blog summary calls the loop a PostToolUse hook, which the paper does not say. [Sourced] — [P2-23](https://arxiv.org/abs/2603.00822), [P2-23a](https://arxiv.org/html/2603.00822v2)
- ContextCov version difference: the v1 HTML states "We did not run controlled experiments with LLM agents" and reports 81% of 723 repositories had at least one violation (10,927 of 46,316 checks, 24%); the v2 HTML adds the SWE-bench Lite agent comparison above. Cite v2 only, and say so. [Sourced] — [P2-23b](https://arxiv.org/html/2603.00822v1)
- McMillan, "Instruction Adherence in Coding Agent Configuration Files" (arXiv 2605.10039, 11 May 2026): 1,650 Claude Code CLI sessions, 16,050 function-level observations, two TypeScript codebases, three models. None of four file-structure variables (size, position, architecture, adjacent-file contradictions) had a detectable effect after multiple-testing correction; each additional generated function was associated with about 5.6% lower odds of compliance (OR 0.944), found post hoc; compliance measured with a trivial target annotation. [Sourced] — [P2-24](https://arxiv.org/abs/2605.10039)
- ActPlane (Zheng et al., arXiv 2606.25189, 23 Jun 2026): argues tool-call guardrails miss system actions that bypass the tool layer and OS sandboxes give opaque errors; proposes eBPF kernel enforcement with 1.9%-8.4% overhead. The abstract does not state a share of CLAUDE.md/AGENTS.md statements needing enforcement. [Sourced] — [P2-25](https://arxiv.org/abs/2606.25189)
- A practitioner guide claims prompt instructions reach "70-90%" compliance and hooks "100%"; I did not open it and found no underlying study. [Unverified] — [P2-26](https://dotzlaw.com/insights/claude-hooks/) (search result only; do not cite)
- Gloaguen: "Agents follow the instructions in these files well" (summary of abstract), yet the instructions did not raise success. [Sourced] — [P2-16](https://arxiv.org/abs/2602.11988)

### Inferences
- [Inference] The strongest honest statement: instructions are probabilistic (McMillan shows non-trivial non-compliance independent of file layout; Anthropic says no guarantee), checks that run code can catch violations the model would not (ContextCov, one preprint, own oracle). "Hooks are 100%" is [Unverified] and wrong as a blanket claim because hooks only cover events they are attached to and can themselves fail open (below).
- [Inference] Because the guard in Andre's setup is written text plus a model's cooperation, it falls on the advisory side of Anthropic's own docs line unless backed by a hook, test or permission rule.

### Gaps
- Not found: a peer-reviewed controlled study comparing Claude Code hooks vs CLAUDE.md instructions for rule compliance. Searches tried: "empirical study coding agent instruction file compliance rate versus hooks enforcement rules ignored" (one web search, results triaged above).
- ContextCov replication by an independent group not found.

## (g) Cross-check against local EVIDENCE.md and Andre's own files

### Takeaway
EVIDENCE.md E1-E13 covers learning science (testing effect, spacing, working memory, learning styles, ADHD). It does not overlap with agent-memory evidence and does not contradict it. Andre's own hooks-build checks are first-hand evidence that written rules are not enforcement and that hooks themselves need adversarial tests.

### Cited Findings
- EVIDENCE.md has no agent-memory entries; E1 (testing effect, lines 25-35) and E8 ("People misjudge what they've learned", lines 123-131) are about human learners. [Sourced] — [L-1](/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:25) and [L-1](/Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md:123). Overlaps: none on sources. Contradictions: none found.
- CLAUDE.md rules: "Fail closed. If something can't be established, it's a failure." and "Anything saved or built on gets checked by a separate agent, which leaves a receipt in checks/." [Sourced] — [L-2](/Users/andre.richardson/Documents/jackson-richards/CLAUDE.md:17) (lines 17-19)
- HANDOFF.md rule 9 "Enforce with hooks, not promises. Target the whole lifecycle, not only Stop"; failures list v0.1 to v0.3 "graded myself with fixtures I wrote, called same-model reviews 'independent'", "Fail-open defaults ... until he required fail-closed". [Sourced] — [L-3](/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md:50), [L-3](/Users/andre.richardson/Documents/jackson-richards/HANDOFF.md:174)
- SELF-AUDIT.md row 1: enforcement that depended on the model's own labels was gameable; row 2: tests used self-made fixtures; row 7: same-model reviews are "not independent verification". [Sourced] — [L-4](/Users/andre.richardson/Documents/jackson-richards/hooks-build/SELF-AUDIT.md:5), [L-4](/Users/andre.richardson/Documents/jackson-richards/hooks-build/SELF-AUDIT.md:6), [L-4](/Users/andre.richardson/Documents/jackson-richards/hooks-build/SELF-AUDIT.md:11)
- Fail-open review of guard v0.4 (a hook-based design): FAIL-OPEN findings include A1 SessionStart failure letting prompts through with no rules, A2 no per-prompt reminder, A3 judge-only catches shown on screen, A6 judge error/timeout behavior undocumented, A18 receipt mtime spoof. [Sourced] — [L-6](/Users/andre.richardson/Documents/jackson-richards/checks/2026-09-24-v04-fail-open-review.md:13) (rows at lines 13, 14, 15, 18, 30)
- DESIGN.md: rule "fail closed"; own limits: keyword checks are "[Judgment] calls"; overlap check "can't prove a page supports a claim". RULE.md: "The end-of-turn hook is the canary, not the load-bearing wall." [Sourced] — [L-5](/Users/andre.richardson/Documents/jackson-richards/hooks-build/DESIGN.md:3), [L-5](/Users/andre.richardson/Documents/jackson-richards/hooks-build/DESIGN.md:61), [L-7](/Users/andre.richardson/Documents/jackson-richards/hooks-build/RULE.md:41)
- Local skill file `.claude/skills/deep-learn/SKILL.md` and `deep-learn-SKILL.md`: not opened by me this session. [Unverified]

### Inferences
- [Inference] Andre's own record supports the claim that a guard sentence is not enforcement: the early guard depended on the model's labels and was gameable (SELF-AUDIT row 1) and even the hook version had paths that passed non-compliant output (v0.4 review A1, A3, A6).
- [Inference] The self-improvement loop he wants maps onto the supported pattern only if each lesson is promoted from a logged mistake with an external signal to a mechanism (hook, test, permission rule) and then verified by an independent check with a receipt, as his CLAUDE.md already requires.

### Gaps
- Did not open `hooks-build/research/source/hooks.md` or the other checks files (hooks-conformance reviews, instruction-accounting, v05 rereview).

### Source register
External (all opened this session unless marked):
- P2-1 https://claude.com/blog/context-management
- P2-2 https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- P2-3 https://platform.claude.com/docs/en/build-with-claude/context-editing
- P2-4 https://arxiv.org/abs/2504.19413 ; P2-5 https://arxiv.org/html/2504.19413
- P2-6 https://arxiv.org/html/2303.11366 ; P2-6a https://arxiv.org/abs/2303.11366
- P2-7 https://arxiv.org/html/2305.16291 (first 100,000 of 150,085 chars read; abstract https://arxiv.org/abs/2305.16291)
- P2-8 https://arxiv.org/html/2409.07429 ; P2-8a https://arxiv.org/abs/2409.07429
- P2-9 https://arxiv.org/html/2308.10144 ; P2-9a https://arxiv.org/abs/2308.10144
- P2-10 https://arxiv.org/html/2304.03442 (first 100,000 of 153,901 chars read; abstract https://arxiv.org/abs/2304.03442)
- P2-11 https://arxiv.org/html/2310.08560 ; abstract https://arxiv.org/abs/2310.08560
- P2-12 https://arxiv.org/html/2310.01798 ; P2-12a https://arxiv.org/abs/2310.01798
- P2-13 https://arxiv.org/abs/2406.01297
- P2-14 https://www.trychroma.com/research/context-rot
- P2-15 https://arxiv.org/abs/2307.03172
- P2-16 https://arxiv.org/abs/2602.11988 ; P2-16a https://arxiv.org/html/2602.11988 (last 3,165 chars unread)
- P2-17 https://arxiv.org/abs/2601.20404 ; P2-17a https://arxiv.org/html/2601.20404
- P2-18 https://code.claude.com/docs/en/memory ; P2-19 https://code.claude.com/docs/en/hooks-guide (both saved in /Users/andre.richardson/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/136fd5a5-589c-4c69-9122-c5a11a2ba4f5/tool-results/ as toolu_01RFKz2dGewvHndMwBMJwo22.txt (memory) and toolu_014YaTSVtSTeUHi16xXQACf7.txt (hooks guide); line numbers cited are from those files)
- P2-20 https://arxiv.org/html/2505.16067v2 ; P2-20a https://arxiv.org/abs/2505.16067 (listed at ACL 2026 per a search result, not opened at ACL)
- P2-21 https://www.letta.com/blog/benchmarking-ai-agent-memory (vendor)
- P2-22 https://www.beri.net/article/zep-vs-mem0-vs-postgres-agent-memory-store-buy-last-2026 (search result only, [Unverified])
- P2-23 https://arxiv.org/abs/2603.00822 ; P2-23a https://arxiv.org/html/2603.00822v2 ; P2-23b https://arxiv.org/html/2603.00822v1
- P2-24 https://arxiv.org/abs/2605.10039 ; P2-25 https://arxiv.org/abs/2606.25189
- P2-26 https://dotzlaw.com/insights/claude-hooks/ (search result only, [Unverified])
Skills: no local SKILL.md opened (0).
Codebase (local, opened): L-1 /Users/andre.richardson/Documents/jackson-richards/EVIDENCE.md ; L-2 .../CLAUDE.md ; L-3 .../HANDOFF.md ; L-4 .../hooks-build/SELF-AUDIT.md ; L-5 .../hooks-build/DESIGN.md ; L-6 .../checks/2026-09-24-v04-fail-open-review.md ; L-7 .../hooks-build/RULE.md ; plus head of .../hooks-build/research/03-phrasing-guidance.md.
