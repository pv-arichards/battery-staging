# Skill reuse and proof of use (for the automatic skill router)

Scope: read-only research from saved files; no web. Every fact has file:line. Anthropic's words are quoted exactly. Jackson's words are quoted exactly. Anything not in the files is under "Not in the saved docs".

Path shorthand:
- S = /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/sources (skills.md, authoring.md, best-practices.md; saved Anthropic pages)
- H = /Users/andre.richardson/Documents/jackson-richards/hooks-build/research/source (hooks.md, sub-agents.md, memory.md, costs.md)
- N = /Users/andre.richardson/Documents/jackson-richards/research_notes/Automatic skill router hooks (existing notes, not redone)
- BS = /Users/andre.richardson/.claude/plans/battery-skill-suite.md
- TH = /Users/andre.richardson/.claude/plans/think-of-all-the-tranquil-hamming.md

Jackson's instruction (BS:263): "Go find out if it's efficient to call skills per prompt, or if agents store them and they're in the context where they can just reference what they've already invoked. And the agent must prove that even still, it is utilizing those skills."

---

## Question 1: does an invoked skill stay in context, or must it be called again each prompt?

### Short answer
- It stays. Per Anthropic: "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns." (S/skills.md:607)
- So calling it again every prompt is not needed. Calling it again when nothing changed adds only a short note. The one case that needs a re-call: after compaction, if the skill was dropped or cut (see below).

### What loads when
- Listing (every turn): "In a regular session, skill descriptions are loaded into context so Claude knows what's available, but full skill content only loads when invoked." (S/skills.md:592; same in H/sub-agents.md is about preload, below)
- Table: default skill = "Description always in context, full skill loads when invoked" (S/skills.md:586). `disable-model-invocation: true` = "Description not in context, full skill loads when invoked" (S/skills.md:587).
- Full text loads at invoke time as one message: S/skills.md:607 (quoted above).
- Listing size limits: 1% of context window, 1,536 chars per entry (S/skills.md:1224, 1230). Already covered in N/skill_matching.md.
- Plugin skill wording: "The full text of a skill or agent loads only when it's used." (per N/skill_matching.md citing S/plugins.md:51; not re-opened by me this run)

### Does the full text persist across turns
- Yes: "stays there across later turns" (S/skills.md:607).
- "Claude Code does not re-read the skill file on later turns, so write guidance that should apply throughout a task as standing instructions rather than one-time steps." (S/skills.md:607)
- What does NOT persist: permissions. "This persistence applies to the skill's instructions, not its permissions: an `allowed-tools` grant clears when you send your next message." (S/skills.md:607). Same at S/skills.md:617: "The grant clears when you send your next message, even though the skill content stays in context; invoking the skill again re-applies it for that turn."
- Same for `model` and `effort` overrides: they last "for the rest of the current turn" (S/skills.md:406, 407). So if a router wants a skill's tool grants/model/effort on a later prompt, a re-call is needed for that. The text itself is not the reason.
- Skill hooks (frontmatter) are different, they last longer: "Claude Code registers them when you or Claude invoke the skill and keeps running them for the rest of the session, on turns after the skill's own turn as well." (H/hooks.md:661)

### What a re-call does
- Same content: "When Claude re-invokes a skill whose rendered content is identical to the copy already in context, Claude Code adds a short note that the skill is already loaded rather than a second copy of the content." (S/skills.md:609)
- Different content: "When the rendered content differs, because the arguments changed or a dynamic context command produced new output, Claude Code appends the full content again." (S/skills.md:609)
- Token cost of a re-call: identical = a "short note" (size not stated in the saved docs). Different = a full second copy added. The skill cost per later request is the whole conversation re-read at cache rate: "Claude Code sends your full conversation with every request ... Claude Code re-reads that history at the cached token rate" (H/costs.md:386). So an extra copy of a skill is paid again on every later request in that session (inference from H/costs.md:386 + S/skills.md:609; Anthropic does not state it for skills specifically).

### Compaction
- "Auto-compaction carries invoked skills forward within a token budget. When the conversation is summarized to free context, Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens. Claude Code fills this budget starting from the most recently invoked skill, so older skills can be dropped entirely after compaction if you have invoked many in one session." (S/skills.md:611)
- Numbers: 5,000 tokens kept per skill (the top of it); 25,000 tokens total; filled newest first; older ones can be dropped entirely.
- Arithmetic from those numbers (mine, not Anthropic's): 25,000 / 5,000 = at most 5 skills at full 5,000-token size survive; more survive if they are shorter.
- Anthropic's fix: "**The conversation was compacted**: invoke the skill again to restore its full content. After compaction, Claude Code can keep only the start of an invoked skill, so put the most important instructions near the top of `SKILL.md`." (S/skills.md:1220)
- For rules that must always hold: "move the rule into a hook ... Claude Code runs a hook every time its event occurs ... whether or not Claude is following the skill." (S/skills.md:1218)
- CLAUDE.md is treated differently: "Project-root CLAUDE.md survives compaction: after `/compact`, Claude re-reads it from disk and re-injects it" (H/memory.md:653). Conversation-only instructions can be lost (H/memory.md:655). A skill is conversation content that gets partial re-attachment (S/skills.md:611), so it is weaker than CLAUDE.md.
- Compaction also happens by itself on long sessions: "your conversation is compacted automatically before the context window fills" (S/best-practices.md:15). Idle compaction exists too (H/costs.md:378; S/best-practices.md:502).

### Subagents
- A normal subagent does not inherit invoked skills: "Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read." (H/sub-agents.md:1095)
- Exception: a fork "inherits the parent conversation instead of starting fresh." (H/sub-agents.md:1095)
- Preload: "Preloaded skills: full content of any skill named in the agent's `skills` field." (H/sub-agents.md:1103). "The full content of each listed skill is injected into the subagent's context at startup, up to the first 32 distinct names in the list." (H/sub-agents.md:623). "Built-in agents don't preload skills." (H/sub-agents.md:1103)
- Without preload the subagent can still call skills itself: "without it, the subagent can still discover and invoke project, user, and plugin skills through the Skill tool during execution." (H/sub-agents.md:623)
- You cannot preload a skill with `disable-model-invocation: true` (H/sub-agents.md:625).
- A skill with `context: fork` runs in a subagent that "doesn't see your conversation history, so the skill's instructions have to stand on their own." (S/skills.md:795)
- Anthropic's own contrast, preload vs fork: "In both cases the subagent starts without your conversation history." (H/sub-agents.md:631)
- Hooks reach subagents too: "Hooks from settings files, managed policy settings, and plugins also run inside subagents." (H/hooks.md:255)
- Workspace precedent: piece 1 proved a train step gets its listed skills injected before its first turn, one run, Haiku only (BS:179; N/earlier_attempts.md:198).

### After /clear
- Not stated for skills anywhere in the saved docs. What the docs do say: `/clear` "starts a new session" for cost totals (H/costs.md:34), "`/clear` starts over." (S/best-practices.md:514), and it costs nothing (H/costs.md:393; S/best-practices.md:494).
- My reading: a cleared session has an empty conversation, so a skill message that lived in the conversation is gone, and the listing returns. This is an inference. See "Not in the saved docs".

### Which is more efficient (per the sources)
- Reusing the copy already in context is cheaper than calling again each prompt:
  - Anthropic designed skills so the body loads once on use: "a skill's body loads only when it's used, so long reference material costs almost nothing until you need it." (S/skills.md:11)
  - A re-call of an unchanged skill gets a short note, not a second copy (S/skills.md:609), so it buys nothing except a permission/effort re-grant for that turn (S/skills.md:617, 406-407).
  - Every added token rides along on all later requests (H/costs.md:386), and Anthropic tells people to keep context small ("Stale context wastes tokens on every subsequent message", H/costs.md:263).
- A call-every-prompt router would therefore waste tool calls and turns for the unchanged case; it also risks a second full copy if the arguments or dynamic output differ (S/skills.md:609).
- When a re-call IS needed:
  1. After compaction, if the skill was older than the 25,000-token budget allows or if it is longer than 5,000 tokens and the needed part sat below the cut (S/skills.md:611, 1220).
  2. In a new session, after `/clear`, or in a subagent with no preload (H/sub-agents.md:1095; /clear is inference).
  3. When the turn needs the skill's `allowed-tools`, `model` or `effort` grant again (S/skills.md:617, 406-407).
  4. When the skill's rendered content should change (new arguments) (S/skills.md:609).
- Conflict to show Jackson (already in BS:66): "Compaction drops older skills; re-invoke; key text at top (skills.md:611, 1220). Conflicts with 'nothing loaded twice'."

### Router design consequence (inference, labelled)
- A router that tracks "skill X was invoked in this session" is not enough to say X is still in context. Fix: have the router also detect a compaction (hooks.md has compaction-related events; not opened in this run) or just treat any skill invoked before the last compaction as "needs re-call". Not verified. See "Not in the saved docs".
- Put the part that matters most in the top 5,000 tokens of each SKILL.md (S/skills.md:611, 1220). Authoring rule from Anthropic: SKILL.md under 500 lines (S/skills.md:553, per BS:69).

---

## Question 2: how can an agent PROVE it is using a skill it already loaded (not just that it loaded it)?

### The gap, in Anthropic's words
- "Seeing a skill trigger tells you Claude found it, not that it did what you intended. To know a skill is working, measure separately whether Claude invokes it on the prompts it should, and whether the output matches what you expect when it does." (S/skills.md:953)
- Instructions are not guaranteed: "there's no *guarantee* that it'll follow your instructions. It can still decide not to do things, or do other things." (S/best-practices.md:43)
- Claude "follows a skill in its first response and stops following it later" is a documented case (S/skills.md:1214).

### What this workspace decided
- Research line: "What a hook can't see. It can prove a skill was invoked, not that its guidance shaped the work." (TH:220)
- Jackson's open question, on "It proves I opened the skill, not that the skill shaped the work": "mitigation for this?" (TH:234)
- Jackson's answer on the success list, on "not that it shaped the work.": "because agents must work from a plan then sections and quotes and examples of how they utilize skills and research must be present and factual before they are green lit for implementation" (BS:22)
- Approved success-list item: "No green light without a plan showing sections, quotes and examples of skill and research use, all factual." (BS:47)
- Record status: R40 "proof the skill shaped the work: asked, no ruling" (N/earlier_attempts.md:128). The BS:22 answer is the closest ruling found; whether it settles R40 is for Jackson to say.
- Jackson's rule on claims: "Cite everything. Every factual claim gets one of two labels ... ˢʳᶜ ... or ⁱⁿᶠ" (ROOT CLAUDE.md, shown in this session's project instructions).
- Jackson on testing: "Tests must prove behavior in real use, not just pass." (N/earlier_attempts.md:221). Live-test precedent: fresh session, read the transcript (N/earlier_attempts.md:262).

### Proof methods (what each proves, what it cannot)

| # | Method | Source | Proves | Cannot prove |
|---|--------|--------|--------|--------------|
| 1 | Skill tool call seen in transcript (or by a PreToolUse hook matching `Skill`) | H/hooks.md:1557 ("a `PreToolUse` hook matching the `Skill` tool fires only when Claude calls the tool"); H/tools-reference.md:52; H/hooks.md:734 (`transcript_path`) | The skill was called, and when (before which tool) | That its content shaped any later step. Also misses a typed `/skill`, which goes through UserPromptExpansion instead (H/hooks.md:1557). Transcript "may lag" the current turn (H/hooks.md:734) |
| 2 | UserPromptExpansion hook | H/hooks.md:1555-1563 | A user-typed `/skill` ran (command_name, args) | Same as row 1: loaded, not used |
| 3 | `claude plugin eval` with a `tool_used: Skill` grader | S/skills.md:1203, 962 | Trigger rate across realistic prompts; with-vs-without-plugin comparison; graders you define or it writes; exits non-zero below a threshold (S/skills.md:962) | Only for skills shipped in a plugin (S/skills.md:957-960). `tool_used` alone = loaded. Output-shape graders are separate (see row 4) |
| 4 | Baseline comparison with output graders (with skill vs without, fresh session) | S/skills.md:955-962; S/authoring.md:752-758 | That output differs from the no-skill run and matches expected behavior: the strongest documented evidence a skill changes work | Proves the skill's effect on the eval prompts, not on each real session. Costs a run per prompt. Authoring doc: "There is not currently a built-in way to run these evaluations." (S/authoring.md:778) (Claude Code now has plugin eval and skill-creator, S/skills.md:962-982) |
| 5 | skill-creator evals | S/skills.md:979-985 | Per-test subagent run, token count and duration, `grading.json` "pass or fail with evidence", `benchmark.json` with-vs-without pass rate, blind A/B between versions, description-trigger hit rate | Same limit as row 4; runs on test cases, not live work. Formats of row 3 and row 5 "aren't interchangeable" (S/skills.md:962) |
| 6 | `/skill-doctor` | S/skills.md:945-949 | Per-skill cost and how often each is invoked; flags never-invoked skills (needs v2.1.252+) | Counts invocations only; nothing about influence. Excludes bundled and enterprise skills (S/skills.md:949) |
| 7 | `/usage` attribution | H/costs.md:60 | Recent usage "attributed to skills, subagents, plugins" as a % of total | Cost share, not influence |
| 8 | Observe the transcript for behavior (does Claude follow the skill's steps, read the files it points to) | S/authoring.md:837-846 ("Observe how Claude navigates Skills": unexpected exploration paths, missed connections, ignored content) | Qualitative evidence by a human or checker reading what happened | Manual, anecdotal, not a gate |
| 9 | Plan with sections, quotes, examples of skill use, "all factual" (Jackson's rule) | BS:22, BS:47 | The agent states what it will take from the skill, with exact quotes that can be grep-checked against the skill file (checkable: the quote exists in the loaded SKILL.md) | A quote can be copied correctly and still not drive the work; the plan is a promise before implementation, not proof of use after |
| 10 | Quote-check at the end: each step of the output cites the skill section it applied; a separate checker (not the author) greps those quotes in the skill text and compares them with the diff or answer | Built from Jackson's rule (BS:22) plus "Anything saved or built on gets checked by a separate agent, which leaves a receipt in `checks/`" (ROOT CLAUDE.md in this session's instructions) | Cites are real; a second reader agrees the step matches the cited rule | Proposal only; not in any Anthropic doc; not built. Still a model reading a model |
| 11 | Hooks that enforce the skill's rule directly | S/skills.md:1218 ("move the rule into a hook"); H/hooks.md:656-661 (skill-frontmatter hooks stay registered for the session) | A must-hold rule actually held on each event (deterministic) | Only rules that can be turned into a check; judgment guidance cannot |
| 12 | Gate: deny other tools until a required `Skill` call (PreToolUse) | TH:211-229 (design draft; not built); N/earlier_attempts.md:125 | Order: skill called before work (loaded-first) | Not use after loading; "never reviewed or built" (N/earlier_attempts.md:126) |

Notes on rows 3-5: eval runs use "graders you define or that it writes for you" (S/skills.md:962), so the grader quality decides what is proven. A grader that checks only that the `Skill` tool was called proves loading only.

### Workspace-specific limit from earlier research
- Nudge by injected text got skills used 84% of the time (Scott Spence, 50 runs, Haiku 4.5, synthetic calls), per TH:215 and N/earlier_attempts.md:125. A third-party figure carried in notes; I did not open the source.

### Strongest combination the sources support (inference, labelled)
- Gate on load (row 12 or row 1), then require the plan with quotes (row 9), then a separate-agent quote check against the actual output (row 10), plus a deterministic hook for each rule that can be checked (row 11), and an eval baseline (rows 4-5) before trusting a skill at all. None of these proves a "mind"; they prove tool calls, quotes that exist, and output differences. State that limit to Jackson plainly.

---

## Not in the saved docs (each with a way to settle it)

1. What `/clear` does to an invoked skill. Not stated for skills. Settle: live test. Fresh session, invoke a skill with a unique marker line, run `/clear`, ask the agent to quote the marker without calling the skill; read the transcript. Expected (unverified): it cannot.
2. Size of the "short note" on an identical re-call (S/skills.md:609). Settle: live test; invoke the same unchanged skill twice, then `/context` before and after, or read the transcript line.
3. Whether a post-compaction re-attach really keeps only the first 5,000 tokens and in what order when more than five skills are invoked. Settle: live test with 7 skills each with a unique marker at line 1 and at the 6,000th token, run `/compact`, ask for each marker; read which survive.
4. Whether the 25,000 / 5,000 numbers apply to manual `/compact` as well as auto-compaction. The text says "Auto-compaction" (S/skills.md:611). Settle: same live test with manual `/compact`.
5. How a hook can detect that compaction happened (PreCompact/PostCompact or similar events). I did not read that part of H/hooks.md in this run. Settle: grep H/hooks.md for the event list at its lifecycle table (H/hooks.md:25-45) and test.
6. How the Skill tool call result appears in the transcript JSON (field names), needed for a checker to prove load order. Settle: open one saved transcript in ~/.claude/projects/ and read a Skill tool_use entry. N/testing_hooks.md:12 names a transcript used for shape; I did not open it.
7. Whether a typed `/skill` message leaves the same transcript trace as a model `Skill` call. Not stated. Settle: live test, both paths, read transcript.
8. Anthropic's own method for proving a loaded skill shaped output beyond evals. None found in the saved docs. The documented tools are evals (S/skills.md:953-985) and observation (S/authoring.md:837-846). Settle: Jackson may want the `claude-code-guide` agent asked about `/skill-doctor` and plugin-evals pages; `plugin-evals` page itself is not saved (only linked, S/skills.md:962). Fix: save that page into S before relying on grader details.
9. How the prompt cache treats the skill message after a cache miss or compaction (H/costs.md:43-49 describe misses and "expected rebuild (compaction or tool-result clearing)" only). Settle: `/cost` Prompt cache line before and after a skill call in a live session.
10. Exact subagent behavior for skills invoked by the parent and then a fork. A fork inherits the parent conversation (H/sub-agents.md:1095), so presumably includes the skill message; not stated for skills. Settle: live test with a fork and a marker.

## Source-check status
- Opened and read this run: S/skills.md (lines 540-640, 936-1000, 1186-1258 plus greps), S/authoring.md (746-850, 1040-1052 plus greps), S/best-practices.md (greps for skill, /clear, compact), H/sub-agents.md (greps; 1093-1108), H/costs.md (greps; 255-262, 384-394, 56-64), H/memory.md (greps), H/hooks.md (greps), TH:195-246, BS (greps; lines 18-24, 43-70, 263), N/skill_matching.md (first 60 lines), N/earlier_attempts.md (125-130, 198, 255-268).
- Not opened: S/plugins.md:51 (quoted via N/skill_matching.md); the plugin-evals page and the how-claude-works/context-window pages (linked, not saved); Scott Spence source.
