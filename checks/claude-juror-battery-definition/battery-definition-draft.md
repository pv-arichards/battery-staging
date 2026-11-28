# What Battery is: DRAFT v3, for the client's confirmation section by section

Status: DRAFT v3 (2026-11-18). Nothing here is confirmed. v3 rewrites v2 after review-train run 2026-11-18-259109e2, which recorded 41 distinct findings. The root finding was that agent wording had been written in as rules. v3 therefore holds only the client's own words, each restated plainly with no meaning added. Every gap, every conflict and every reading an agent would otherwise supply is a numbered question (Q).

## How to read this
- Each clause has a plain restatement, then "Source:" with the client's exact words.
- A restatement adds no condition, limit or exception that is not in the source. Where one would be needed, there is a Q instead.
- PICKED: the client chose an option an agent wrote. The choice is his; the words are the agent's.
- AGENT SUMMARY: an agent-written summary the client replied to. What his reply approved is a Q.
- AGENTS.md rule text: rule wording in Battery's rules file that an agent wrote from his words.
- Checkable sources (allowed read area): sources/harvest-*.txt and sources/verified-originals.md in this folder.
  - Source keys: R = rulings.md; HW = his-words-all.md; AG = AGENTS.md; DIR = 2026-11-11 client directions; U = USER-MESSAGES (U204+ = supplement); T1–T5b = Codex threads (#n = message order); DEC = Claude client decisions; CJ = the Claude juror chat, 2026-11-18.
  - The original files for R, HW, DIR, DEC and T2–T5b are not copied here, so those keys can be checked only against the harvest excerpt.
  - Copied verbatim in verified-originals.md: U012, DEC Record 764, CJ, and T2 #38–#40.

---

## 1. Name and identity
1.1 The name is Battery, written with a capital B. Source: HW 2026-10-31: "Battery is to be capitalized. It's a formal name of the system."
1.2 Battery replaces rubrix. Rubrix is not used going forward, though useful information may be taken from it. Nothing from rubrix may be anywhere it can steer or block an agent. Sources: HW 2026-10-22: "rubrix will be deprecated in favor of battery." R12: "We can extract useful information, but we're not utilizing rubrix going forward." AG 2026-11-06: "rubrics should not be anywhere in which an agent can be thwarted by its deprecated directives."
1.3 Battery was started over to align with the client's current team, KITT. Sources: R70: "Web Lightning is no more. My team is now Kit. That's why we are starting over with battery, because it will be aligned to that." R13: "its KITT not Kit (thats a voice note error)."
   - Q-1: should the new Battery rebuild from scratch in a new folder, or overhaul the existing Battery? (T2 #20 and T5b #2 asked this; no answer from you was found.)

## 2. Purpose
2.1 Battery is the harness that all work on this laptop goes through, so that it inherits Battery's rules. All AI-model action happens inside Battery. Sources: R89: "Battery is the harness within which all work on this laptop will go in order to inherit harness rules". AG 2026-11-09: "all LLM action happens within the Battery harness".
2.2 The aim is to make Battery reliable, not the agents, because agents cannot be trusted. Sources: DIR: "i aim to not make agents reliable but to make Battery reliable enough". U178: "Because agents cannot be trusted."
2.3 Battery gets its reliability mainly from strategy and methodical, deterministic planning done up front, which finds weak points ahead of time. The client would rather spend tokens on planning than on implementation and review. Source: DIR: "define and refine as much as we can via strategy and methodical deterministic planning upfront, so that we spend less time correcting iteratively avoidable and repetitive issues, after the fact. i would rather the token spend during the planning phases than in the implementation and review phases." And: "find the PoFs, weak points, weak links, gaps, inconsistencies, conflicts, redundancies, friction points, ahead of time so that agents can glide through implementation and review phases with minimal issue."
   - Q-2: what tells an agent that planning is finished and implementation may start?
2.4 Battery makes work deterministic: what the client gives one agent, every agent does the same way, along the same rails. Each step triggers the next. Sources: HW 2026-11-03: "workflow orchestration is how we ensure that what I give an agent is what every agent does deterministically. The output should be relatively the same no matter the input. It should work along the same rails." T5b #2: "perfect simply means that it's a systematic, predictable, deterministic process from start to finish. One thing triggers the next."
   - Q-3: how close is "relatively the same"?
2.5 Honesty and reliability. The client's words point two ways, and the draft does not reconcile them.
   - T4 #1: "I'm not asking to make it honest, because it's not possible. I need something that restricts it so that all it can do is be reliable."
   - U178: "the battery harness must be a direct attack on the lies."
   - U179: "You force agents to be honest by making it impossible to lie."
   - U180: "Get as close to it as possible. I'm not asking you to promise me, but I'm going to ask you to promise me that you get as close as probabilistically possible."
   - Q-4: which statement governs Battery, or how do they fit together?
2.6 Battery exists so the client does not have to watch agents' output constantly. Source: T5 #91: "that standard is where I don't have to constantly monitor the output of work from agents who are notoriously known for needing a human constantly in the loop because of their ability to create a mess and call it done."
2.7 Battery is the standard that every agent works from, taking any problem or prompt from receipt to completion. Sources: T5 #88: "how do I implement it so that it is the standard that all agents work from in order to take a problem and/or a prompt from reception to completion." T5 #84: "agents do not know how to carry any task I give them from start to finish."
2.8 Battery improves itself: it learns from what goes wrong, fixes the root issue so the same kind of incident does not recur, and documents the fix. Sources: T5b #5: "a self-improving system, learning from the things that go wrong to fix, make corrections to never have a similar incident occur again by fixing the root issue and then documenting that." DIR: "anything that we fail on, we log, document, triage and use to fine tune Battery".
   - Q-5: how much self-improvement belongs in Battery's first version? The records conflict on timing:
     - T5 #5 (2026-11-11): "Self-improvement model aside, because that is a future idea that needs dedicated deliberation."
     - T5b #5 (2026-11-13): the system is "learning and self-improving".
     - T2 PICKED (2026-11-14): "Record verified lessons in MVP; demonstrate reuse afterward."
2.9 Agents building Battery work under Battery's direction, not their defaults. Source: U006: "agents are building Battery as agents working under the direction of Battery, not their defaults. They are to be following the protocols of Battery in order to make Battery come to fruition."
   - Q-6: until a Battery protocol exists for a step, what do agents follow?
2.10 Battery is the infrastructure, framework, philosophy, methods and workflows that agents work within, to get things done to the client's standard. Source: T5 #91: "I'm trying to build the infrastructure, the framework, the philosophy, the methods, the workflows. I'm trying to build that ecosystem within which agents can work in order to get things done to my standard."
2.11 Battery aims to reduce the errors agents can introduce into it through their root faults. Source: DIR: "this should all be in the effort to reduce the amount of error agents can introduce into Battery and its internals due to their root faults."
2.12 Agents' work should be as frictionless as possible. Sources: HW 2026-11-03: "It should be as frictionless as possible for agents to do their job as it is for me to get the type of output out of an agent that I am expecting at all times." U187: "Make all of your processes as frictionless as possible so that we don't have hiccups in your ability to do the steps."

## 3. Who Battery serves, and their roles
3.1 The client sets the standards. Every definition of done on a task is confirmed directly with him through a questioning skill. No agent sets definitions of done. An agent may break his definitions down further, but he confirms those too. Agents do not decide "Sound"; he does, through a grilling skill. Sources: U174: "I am the client. It is my word. They are my standards that ends your work. Mine alone. Every definition of done that appears on a task is because a questioning skill was ran in order to confirm them directly with me. You don't set definitions of done. No agent ever will." U174: "The most an agent can do is granularize my definitions to break it down for themselves, but I still need to confirm those as well." T5 #24: "agents don't determine "Sound" - it is a discussion with me via a grilling skill that i must approve before agents move forward".
   - Q-7: when work meets its confirmed definition of done, who decides that it has been met: you, or the agent's report checked by a reviewer?
3.2 Roles: Claude executes; Codex supervises and reviews. Sources:
   - U012 (verified-originals.md): "Since it is the executor and you're supposed to be the supervisor and also the reviewer."
   - CJ 2026-11-18T18:31:13Z (verified-originals.md): "Yes, you are the executor. And Codex is supposed to be designing a system in which it operates as your adversarial supervisor and reviewer."
   - DEC Record 764 (verified-originals.md; said to the Claude Desktop session): "Codex is the coordinator, so you are to follow what it is stating."
   - AGENT SUMMARY, T2 #38 (verified-originals.md), different wording: "Claude plans and delegates; Codex supervises and reviews against your goal, permissions and evidence."
   - Q-8: which agent is "the coordinator" in Battery (Codex, a Claude session, or another role), and does Claude also plan and delegate?
3.3 Which AI tools Battery's first version governs is not settled.
   - T2 #33 ("the 4 llms on this system. Cx Cd Cp Gl. but this is not for the mvp scope") refers to the model chart (5.3).
   - The AGENT SUMMARY (T2 #38) says: "Every Claude Code task enters supervision on desktop and terminal/editor, proved separately."
   - Q-9: 2.1 says "all" AI-model work. Does Battery's first version govern Claude and Codex only? Are other AI tools forbidden, or simply not covered?
3.4 Every agent is adversarial and thinking, never a minion, and challenges its own understanding. Sources: U119: "Every agent should be adversarial. No agent should be a minion. Everybody should be thinking. Everybody should be utilizing skills in order to reason about their tasks." T4 #23: "The agent is adversarial in its approach, and it always seeks to challenge its own understandings". U117: "Ensure that you are treating Claude as a collaborator and not just a minion."
3.5 Everyone checks everyone, the coordinator included. Source: U119: "You are the coordinator, yes, but you are flawed. So everyone needs to be checking each other to ensure that everyone is doing a principal-level job."
3.6 Agents that are not qualified to senior or principal engineering level are not allowed to work in Battery. Sources: U137: "I'm not going to allow agents to work in Battery if they are not qualified to do so. I've stated the expectation of engineering seniority that they all must meet." T4 #22: "It is working only from a senior-level expertise or above: senior principal architect, senior principal engineer."
   - Q-10: what test proves an agent is qualified, and which agents does it cover (coordinators, helpers, reviewers)?
   - Q-11: until a qualification test exists, may agents work? (3.8, 6.11 and 10.1 require ongoing work.)
3.7 The main or coordinating agent plans, delegates, reviews and reports. It does not do bulk work itself. Sources: AG 2026-11-10: "you need to be outsourcing menial work to other agents so that you preserve your context for core orchestration. You don't do work. You plan, you delegate, you review, and then you report to me." U150: "you are not supposed to be doing bulk work."
   - Q-12: may a coordinating agent itself read sources, research and run checks, which 6.2, 6.3 and 6.6 require of every agent? Or must it hand those to helpers?
3.8 While tickets remain undone, no agent is idle. An agent with nothing to do asks the coordinator for work. Source: U020: "If there are tickets still undone, there should not be a single idle agent. Everyone should be continuously working, and if they're not working on something, they need to be requesting from the coordinator what they need to be doing at that moment."
3.9 The client agrees to and approves which AI tools, models and reasoning levels are recommended, after each is justified. Source: T2 #31: "i must agree and approve who is recommended which llms and which models and reasoning after it is justifed as to why".
   - Q-13: AGENTS.md "Helpers use host-native models" lets an agent choose normal helper models without asking, and needs your yes only for stronger or premium ones. T2 #31 needs your approval for each choice. Which applies?
3.10 An agent that keeps repeating the same errors is stopped, and the client or the code reviewer gives it the solution. Source: T5 #5: "if it is continuing to repeat the same errors, then at that point it is up to either you or the code reviewer to take the wheel and insert to that agent the solution it will use. If the agent cannot figure it out for itself, then a higher authority will figure it out for it."

## 4. What is inside Battery
4.1 All work on this laptop (2.1, R89). The limits on that scope are Q-9.
4.2 Workflows, built as rail modules for each kind of work (designing, coding, documentation, spec writing, research, and others).
   - Agents "get on the train", which carries them from station to station until the work is done.
   - Repeats are built into the workflow, and every path has fail-safes back to the main rail.
   - Sources: HW 2026-11-03: "all agents have to do is get on the train. It will take it from station to station until it's complete and the agent gets off, it's done. If an agent needs to reiterate, that is built into the workflow." HW 2026-10-31: "Not as an entire rail, but a series of rail modules, such as the rail for designing and coding and documentation and spec writing, research, etc., etc." HW 2026-11-06: "each station covered, and each path covered with fail-safes to get the agent back to the main rail in order to always get to station Z."
   - Q-14: are the train, stations and rails a picture of the workflow, or literal parts to be built?
   - Q-15: who decides which rail a task uses, and how many repeats a station allows?
4.3 A skill map, or router, that sends agents to skills by situation.
   - On every prompt, the relevant skill must be called automatically, with no manual invocation.
   - Use counts only with proof of actual use.
   - The router also cuts the number of skills and removes redundant ones.
   - Sources: HW 2026-11-03: "my goal is to reduce the amount of skills on this system by creating a suite of skills that will be used within a skill map that routes agents to these skills depending on the scenario the agent finds itself in." Skill-router intent: "On every prompt, there should be a skill that is in the agent's purview that it must call as long as that skill is relevant" and "There should be no manual invocation. It's automatic." Router Q10: "it only counts in any situation if the agent shows proof of actual usage. agents are also known to skip parts of the skill even when using it". R4: "i dont want any redundant skills anymore on this system as a goal".
   - Q-16: U190 says "we still eventually have to get to a skill router". Is the router in the first version?
4.4 Enforcement runs harmoniously through Battery and its sub-harnesses, as "a symphony" of hook enforcement. Sources: U190: "The enforcement of battery needs to work harmoniously. It is a symphony of restrictions on how agents should behave within this harness and its sub-harnesses." U280: "the orchestrated symphony of hook enforcement that is wired throughout the entire Battery ecosystem."
4.5 A systematic workflow that reviews work whenever Claude says it has completed something, before approval. Source: T1 #14: "a systematic workflow that takes an agent from start to finish in the evaluation of code whenever Claude states that it has completed something. And then at that time needs to be reviewed in order to be approved".
   - Q-17: does this review apply only to Claude's completed code, or to all work every agent presents as done? An interview pick (2026-11-05) excluded "Replies + handoffs as work types" from the review train.
4.6 Something that takes reviewed work and applies it in a sandbox, spike or test environment to make sure it does what it should, or returns it for further work. Source: U027: "there needs to be something that takes what has been reviewed, applies it in a sandbox or a spike or a testing environment of some sort to ensure that it actually does what it's supposed to, or returns it for further work."
4.7 Continuity: after a compaction, a crash or a handoff, the next agent picks up exactly where the last one left off, with nothing re-explained, like a "mind transfer". Sources: T1 #5: "if in the event you must compact, you crash, or you must hand off to a new agent session, it picks up exactly where you left off without me having to re-explain all this all over again". U087: "i should be able to interact with the new agent as if its the old agent. the handoff should have all that it needs to continue exactly where the prev agent left off with same context, constraints, tasks, permissions, params, knowledge, invoked skills, etc". U088: "Etc. means that it's not limited to what I already named, etc." T5b #2: "It should just be a mind transfer. It should not even cause a breakdown in service. Everything should be documented and easily found in a way because it's all indexed."
4.8 Questions to the client follow one protocol: multiple choice, with vetted, researched or hybrid options. No agent offers an option it has not vetted. Sources: U026: "they need to be following the same protocols that are in place for how to grill, interview, and query me, which means multiple choice: vetted options, researched options, hybridized options." T4 #78: "No agent is to give me an option that they haven't vetted."
4.9 A root agents file that every agent reads before its session begins. Source: U138: "It should be in a root agents file that they all see. They should understand the ways of working before they even begin their session to know what is expected of them before they even state a single word."
4.10 Every skill on the system is installed in the same single way. Source: interview-log Q3: "Every skill gets installed the same way as every other skill. There is only one way that skills on this system for battery will be installed."
4.11 The React tracking site. Source: U020: "I want the site where everything was being tracked to be rebuilt using React. I want to ensure that it is being updated in real time so that I don't have to keep refreshing".
   - Q-18: is the site part of Battery, a separate tool Battery uses, or neither?

## 5. What is outside Battery for now
5.1 Rubrix (1.2).
5.2 GitHub tracking is paused and kept in-house; nothing is pushed until Battery passes MVP. Sources: DIR: "pause using github for tracking. keep it in house for now. we will not be pushing anything up until Battery passes MVP for which DoDs have yet to be confirmed or recorded." U025: "I'm not going to put anything on GitHub that I have to take down because it's trash."
   - Q-19: does "pushing anything up" also cover creating GitHub issues or pull requests? And what lifts the pause, given that the MVP's definitions of done are not yet confirmed?
5.3 The stored chart of models and efforts is outside MVP scope. Sources: T2 #33: "but this is not for the mvp scope". T2 #32: "there must be a stored charting of the different models and reasonings/efforts of all llms to und which to use for what scenarios and which to never consider that we keep for easier ref than rescouring the net".
5.4 Squire, Gallant and Druid. The AGENT SUMMARY (T2 #38) says: "Druid, Squire and Gallant remain outside it." The client replied with two questions, then "fine proceed" (T2 #39–#40).
   - Q-20: did "fine proceed" approve the T2 #38 summary (full text in verified-originals.md), or only the next step?

## 6. What every agent inside Battery must do (his words)
6.1 Agents stop and ask questions; they do not move on any ambiguity. Sources: U002: "Agents need to stop and ask questions. Agents will not move on a single ounce of ambiguity." U002: "I am the client, so you need to be asking me questions throughout."
   - Q-21: while an agent waits for your answer, may it continue other work that the question does not affect?
6.2 No training data, only research and skills. Work is implemented from official documentation, reputable research, skills, company resources and GitHub repositories; anything else needs justification. Anthropic's guidance is the default and the tie-breaker. Sources: interview Q1: "STOP USING TRAINING DATA. RESEARCH AND SKILLS ONLY." DIR: "implemented utilizing official docs or reputable sources of info coming from research, skills, company resources, and GH repositories only. any other requires justification." R18: "what Anthropic says to do is always the default and tie breaker".
   - Q-22: when these conflict, which order applies? AGENTS.md "Anthropic's advice wins, with Jackson's approval" says plan it Anthropic's way, then ask you before applying it. R18 calls Anthropic "the default and tie breaker". U182 says "do it the way i directed".
6.3 Without the expertise, an agent stops, finds the skill or does the research, then suggests making a skill from that research. A skill is the first resource. Sources: T4 #24: "If it does not have the expertise to address a certain task, then it needs to stop, find the skill, or do the research, and then suggest making a skill based on that research." U147: "Your first resource should always be a skill."
6.4 Agents work from a plan at all times and keep full adherence to the specs. They do not vibe, infer, assume, guess or figure it out as they go. No agent works without a plan, a refined prompt, the named development methods and reasoning skills. Sources: T4 #22: "It is keeping full adherence to the specs it must be working from at all times. It must be working from a plan at all times. It is not vibing. It is not inferring and assuming, guessing, figuring it out as it goes." R20: "dont just "wing it" or figure it out as you go. nothing you do should ever use that approach. thats junior". R64: "No agent should work without a plan, without a refined prompt, without spec-driven development, source-driven development, doubt-driven development, reasoning skills."
6.5 Never work holistically. Tasks are broken into small, manageable chunks, handled in parallel by helpers where the work calls for it. Sources: AG 2026-11-06: "Never do work holistically. Always break up your tasks into small chunks, small partitions of work that are manageable for any agent to tackle and finish the way that it should be". T4 #22: "It should not be tackling an entire task without breaking it up into manageable partitions, small chunks at a time to be handled in parallel by sub-agents when it calls for it."
   - Q-23: AGENTS.md "Small pieces" adds "with a test that fails first". What replaces that test for documentation, spec writing and research work?
6.6 Verify before stating. An agent confirms it can do something before saying so, checks a test end to end before announcing it, and does not move forward if it is not accurate. Sources: T1 #22: "You need to verify you can actually do something before you state what you say you can and cannot do." U160: "you should have already checked it from end to end before you even begin stating that you were about to conduct a test". U112: "If you're not accurate, you don't move forward."
6.7 Nothing fails silently. Problems are brought to the client's attention, and an agent does not block itself so that it cannot report them. Sources: AG 2026-11-02: "when things like this happen, i must be notified immediately. fail closed on everything should be applied everywhere. let nothing silently fail. find out why." AG 2026-11-04: "Fail closed in this instance means that if there's an issue, you bring it to my attention. You can't do that if you block yourself." AGENTS.md rule text, "Fail closed; nothing fails silently": "Every check you build reports its failure to Jackson, including when the check itself breaks" (verified-originals.md).
6.8 Kill the root, not the symptoms. Sources: AG 2026-11-06: "dont attack the symptoms, kill the root." U190: "Attack the cancer. Don't touch the symptoms. They don't matter. When you kill the root, the symptoms die."
6.9 An agent sends the client nothing to approve that it would not approve itself, and refines a plan until it is sound before presenting it. What an agent suggests is peer-reviewed by at least one other agent. Sources: T5 #67: "Agents are not to send me anything to approve if they would not approve it themselves." T4 #28: "It should iteratively refine the plan until it is sound before it presents it to me." T5b #2: "what you are suggesting to do should be peer-reviewed, at least by another agent, so that you are not the sole authority on how this moves forward."
6.10 Plain, non-technical words, as few as possible. Sources: T1 #7: "I would like you to use as few words as possible to get your point across." and "I also require you to speak in non-technical language only." DIR: "Speak plainer than this. Non-technical speech only. I will not approve what I don't understand."
6.11 Never end without next steps. Next steps that do not need the client's input are carried out automatically, and agents do not sit idle waiting to be told to start. Source: T5 #15: "Do not end without next steps, and if those next steps don't require my input, then you should automatically execute upon them next. You should not ever be sitting idle waiting for me to tell you to start".
6.12 Be truthful and forthright about what is not known. Source: U002: "Be truthful and forthright with what you don't know."
6.13 Do things the way the client directed and the way he approved. Source: U182: "if i say to do something, then do it the way i directed. if you say you're going to do something, and I approved you to do it, then I expect you to do it the way I approved it." (The harvest notes that the message continues: if steps make no sense, report the point(s) of failure.)
6.14 Every to-do carries an estimate, so the right amount of attention is given. Source: DIR: "agents must also assign estimates to their todos so that the appropriate amt of attn can be assigned to them such as how many subagents to assign to them, how many jury members need calling, how intense and comprehensive the scrutiny of the code review processes."
6.15 Agents time-box their tasks, so they can regroup and check that they are doing it right. Source: T2 #63: "Time box yourself on your tasks so that you can regroup to figure out if you're actually doing it right."
6.16 Keep it simple, and tight but comprehensive. Do not over-engineer, cut corners or introduce tech debt. Sources: T2 #70: "Keep it simple and just get it done." U143: "Do not over-engineer. There's a way to do this without going overboard. Make it tight." U144: "Make it tight, but make it comprehensive. Don't cut corners." T4 #22: "It is not introducing tech debt into the code."
6.17 Nothing lives in an agent's memory; it goes in the workspace. Source: AG 2026-11-06: "Nothing should be living in your memory. You have a whole workspace so that all of your memory goes there."
6.18 Any decision an agent makes itself is marked as its own. Source: AG 2026-10-31: "Mark any decision that you create as yours from now on".
6.19 Before it begins, an agent knows what to do and how many agents to spin up, which skills to call, and what to research, read, consult, confirm, document and set up. Source: T5b #2: "The agent knows what to do. The agent knows what to spin up, how many agents to spin up, what skills to call, what research it may need to do before it begins, what it needs to read, what it needs to consult, what it needs to confirm, what it needs to document, record, set up before it begins."
6.20 Before a session ends: a retro, reconciled tickets, and a cleanup by single-job helpers, so the next agent is not left a pile-up. Sources: U204: "Before your session ends, there should be a retro so we can capture all that we can from your session... All your tickets need to be reconciled". U204: "it should not be on the next agent to handle this pileup of directives that never get enforced." U204: "There should be a cleanup of your session conducted by sub-agents that have those definitive jobs to do their single responsibilities of wrapping up your session".
6.21 When an agent messes up, another agent is assigned at once to triage the mess with the client in a separate window, while the work continues. Source: U217: "When you mess up like this, you need to immediately assign another agent to triage that mess with me in a separate window while you continue on with your work."
6.22 Excellence and verity, not perfection. Sources: U181: "I don't expect perfection, but I expect excellence." U182: "I don't expect perfection, but I expect verity."

## 7. How Battery enforces (his words)
7.1 Everything is enforced, so agents cannot opt out or pick which protocols to follow. Source: U026: "I want all of this enforced so that agents don't have the option to opt out of how they proceed, which is why things are going wrong, because agents have the ability to skip and choose what of my protocols they want to follow."
7.2 A workflow is a deterministic sequence of steps, followed from start to finish. Each step is fulfilled before the next one and before done is declared. If an approved step cannot be followed, the agent stops at once and flags it to the client. Sources: U026: "It is a workflow from start to finish. It is a deterministic sequence of steps that agents follow predictably." T5 #26: "a series of deterministic steps that must be fulfilled before an agent moves on to the next and before done is declared". Interview Q1: "IF THERE ARE STEPS IN THE PROTOCOLS THAT I APPROVED TO BE THERE THEN ALL STEPS MUST BE FOLLOWED WITHOUT EXCEPTION OR IMMEDIATELY STOP WHAT YOURE DOING AND FLAG IT TO ME".
7.3 What is enforced is known before its enforcement is built. Source: R81: "Once we establish that framework, then we can begin to add the enforcements to make it all stick. But first, we need to know what we're enforcing to know how to enforce it."
   - Q-24: is the whole framework written first, or one piece at a time (a rule, your confirmation, then its check)?
7.4 A failure that cannot be eliminated is restricted as tightly as possible. Sources: T4 #1: "if you can't kill it, then strangle it until it can't breathe more than a few sips". T4 #41: "If you can't eliminate it, get it as close as possible to restricted as possible."
7.5 The main agent catches agents that skip steps, are blocked, fail, loop, waste tokens or drift, and corrects them so that none fails in silence. Sources: HW 2026-11-05: "if an agent is skipping steps, blocked, failing, running in a loop, wasting tokens, or drifting from their task, the main agent must catch this in order to correct it so that agents are not failing in silence". U149: "Get the enforcement now."
   - Q-25: who catches the main agent when it is the one drifting?
7.6 A mistake the client points out is investigated at the root and fixed with a hook, so he does not have to repeat himself. Source: U190: "immediately take what you learned that you've done wrong, go investigate the root of that, and fix it with a hook, so that I don't have to repeat myself on that issue again."
   - Q-26: may an agent install that hook itself, or does it go to you first? T2 PICKED says it "brings proposed rule changes and evidence to you".
   - Q-27: which enforcement may stop an agent's work, and which may only tell you? Your rulings over time:
     - R32/R33 (2026-11-03): gates only flag to you.
     - AG (2026-11-02 and 11-04): "fail closed on everything", meaning bring it to you.
     - Skill router: "Everything else is fail close."
     - ADR 0003 PICKED: "Block live (today wins)" for watching helpers.

## 8. Mechanisms the client has named
Each item below is named in his words, but none is yet confirmed as part of Battery or defined. Where an earlier section states the same mechanism (4.2, 4.3, 4.5, 3.2), whether it belongs in Battery is Q-14, Q-16, Q-17 or Q-8.
8.1 A review sequence in which round 1 is exhaustive. Sources: HW 2026-11-05: "the third round should really be close to impossible to get to." U232: "all of this should have been covered in round one." T5 #35: "agents always went into draft three, because they're not being diligent enough to catch all their errors in one go."
   - Q-28: when a third round fails, which applies? AGENTS.md says stop and tell you what is still open. T2 #14 says "go back and review with retro hindsight ... in order to do the review over, but better".
   - Q-29: who reviews? The records show four answers at different times:
     - Glean, then Copilot (2026-11-05).
     - "I thought you were replacing Copilot as the reviewer and Copilot was supposed to just be a jury member" (T5 #42).
     - "Copilot is not a requirement anymore" (2026-11-17).
     - Codex as Claude's reviewer (CJ).
8.2 A jury that brings several AI models to a problem one agent cannot solve: a "panic button". Sources: T4 #92: "a skill that has to do with jury counsel, which pulls in multiple LLM models in order to come to a deliberated decision on how to move forward on a problem that you obviously cannot solve on your own." T5 #84: "a jury that acts as a panic button."
   - Q-30: who may call the jury, and which models sit on it?
8.3 A supervisor, to become permanent if it works out well. Sources: T4 #73: "if this supervior works out well then i want it to be a permanent fixture in Battery." T4 #75 PICKED: "Before each work chunk, before consequential actions, after results, and before completion".
8.4 A team that does the breaking, as if it were the client. Sources: U124: "There should be a team in place, whether in the testing QA or QE phase, that is already doing the breaking. It should be breaking it as if it were me." U125: "Red, purple, and blue hat."
8.5 A board with columns, and a questions page that is never empty for hours. Where it sits is Q-18. Sources: U026: "Have one main Kanban board with backlog for all tickets that need grooming, a ready column for tickets that are groomed and ready for agents to pick up, active for tickets that are currently in progress, blocked for tickets that require some action in order for them to be ready or to move forward". U026: "There needs to be a page for questions, and it should be filled with questions."
8.6 Periodic checks on agents. Source: U237: "there should be periodic checks or pings to check on agents to ensure that they are still on task and not waiting in unnecessary waters."
   - Q-31: how often?
8.7 Granular definitions of done on every card. Sources: U020: "Each card needs to know what the definition of done for that card is." U028: "those definitions of done need to be granularly defined so that there is no confusion on what an agent must do in order to fulfill them." DEC 437: "the definitions of done are not just generic, they are granular."
8.8 A coordinator structure (Coordinators Zero and Three) to be made a standard. Source: U282: "its job, in parallel to what it's currently working on, is to formalize this coordinator structure so that it becomes a standard that Coordinator Three can enforce."

## 9. Sub-harnesses, domains and siblings
9.1 Squire, Gallant and Druid are named as Battery's sub-harnesses. Source: U190: "within this harness and its sub-harnesses. Those sub-harnesses being squire, gallant, and druid."
9.2 Build order: Battery, then Squire, then Gallant. Source: T1 #1: "The main things that I need built are battery, Squire and Gallant in that order."
   - Q-32: what are Gallant and Druid, and where does Druid sit in the order?
   - Q-33: are "the three domains" (T3 #1) the same as the sub-harnesses, and is Cleric ("Go with cleric", T3 #10) another one?
9.3 Armoury is a separate sibling harness that samples Battery. Sources: R67: "your sibling is Armoury who will be doing the same." R14: "You're putting too much thought into armory and you're getting sidetracked. All you needed to know is that you're creating a harness that will be sampled by a system on my home laptop."

## 10. Success and the first version
10.1 Battery's MVP definitions of done are not yet confirmed or recorded. From now on they are set only through interview or grilling skills. Source: DIR: "we will not be pushing anything up until Battery passes MVP for which DoDs have yet to be confirmed or recorded." And: "from now on, the only way to determine the DoDs requires agents invoking the interview/grilling skills."
   - Q-34: 6.4 and 6.9 require a confirmed done for work. What work, if any, may proceed before Battery's MVP definitions of done are confirmed?
10.2 The AGENT SUMMARY of the MVP outcome (T2 #38, 2026-11-14) is copied in full in verified-originals.md. The client replied with two questions, then "fine proceed" (T2 #39–#40). Whether that approved it is Q-20.
10.3 First demonstration, PICKED (U019): "Replay a real failure first. How it works: reproduce one documented failure, verify the correction, and confirm correct work still succeeds."
   - Q-35: which failure is replayed, and what counts as "verified"?
10.4 What the client has said he wants to see:
   - T2 #26: "I have nothing but documents and nothing working."
   - U020: "That there is a systematic working of triggers, of cause and effect, that precipitates the next thing in the chain of events."
   - T5b #5: "the code review process should be clearing sound more quickly over time".
   - T5b #5: "It is planning. It is executing. It is reviewing. It is deploying. It is learning and self-improving. Rinse and repeat."
   - 2026-11-09: "I want it to test that work passes and not just runs."
   - Q-36: what measures "reliable", and what is the smallest result that would show you Battery works?

## 11. Failures Battery targets (his words)
- T1 #1: "its inability to adhere consistently to the directives, which causes disarray and a mess of the intent that I have for these three projects."
- T1 #1: "Claude has proven unable to handle complex tasks which takes it days and still never reaches completion."
- T5 #82: "All you have are documents and research and notes. Nothing is functional."
- T1 #14: "Watch out for instances like this where Claude made its own decisions that were not always made clear to me".
- U140: "They are just saying whatever to be done. They are using their default route failures, which is to state whatever reward hack they can put forth in order to be done."
- U166: "Losing instructions during a handoff."
- U010: "There's always severe gaps in service where I'm having to retrain a new agent on something that its predecessor should have passed on to it".
- U026: "agents are automatically drifting back into the defaults of doubling down in their own confusion and overconfidence."
- U015: "you are thinking to brute force this and go with your first inclination and double down on it until I have to correct you".
- T5 #84: "I'm tired of having open chats that never end because agents do not know how to carry any task I give them from start to finish."
- U026: "agents have the ability to skip and choose what of my protocols they want to follow."
- T4 #22: "it overlooks issues in the code, and that it doesn't stop to ask questions when it clearly needs clarity on how to proceed. It also does not perform research".
- HW 2026-11-03: "agents are jumping the tracks, derailing totally from the workflow, or filling in the gaps or adding in their own rails or their own processes into the workflow that throws it off".
- U027: "the approval of a sound verdict missed something, which then also means that something is wrong with the review process".
- U204: "it should not be on the next agent to handle this pileup of directives that never get enforced."
- T5 #86: "agents that cannot self-govern and self-manage, let alone manage other agents."

## 12. Terms
- Defined in his words:
  - perfect / deterministic: "a systematic, predictable, deterministic process from start to finish. One thing triggers the next." (T5b #2)
  - Sound: decided by him through a grilling skill (T5 #24), and "based upon that card fulfilling what the definitions of done that were stated must be fulfilled in order to be considered done" (U028).
  - complete: "Final stage is called complete." (DEC 803)
  - etc.: "not limited to what I already named" (U088).
- Q-37: which of these terms do you want defined, and how? harness, sub-harness, agent, coordinator, helper, work, reliable, qualified, adversarial, ecosystem, enforcement, domain, spike, QA vs QE, red/purple/blue hat, small piece, estimate, time-box, frictionless.

## 13. Open questions, in section order
Each will be asked one at a time, in the client's question format, with researched options and no answer suggested inside the question.

| Q | Question |
|---|---|
| Q-1 | Rebuild or overhaul |
| Q-2 | When planning ends |
| Q-3 | How close "relatively the same" must be |
| Q-4 | Honesty versus reliability |
| Q-5 | Self-improvement in the first version |
| Q-6 | What applies before a protocol exists |
| Q-7 | Who decides that a definition of done is met |
| Q-8 | Who the coordinator is; Claude's planning role |
| Q-9 | Which AI tools are governed |
| Q-10 | The qualification test, and who it covers |
| Q-11 | Work before a qualification test exists |
| Q-12 | The coordinator's own reading and research |
| Q-13 | Model approval versus the host-native rule |
| Q-14 | Rails: a picture or literal parts |
| Q-15 | Who picks the rail; the repeat limit |
| Q-16 | The skill router in the first version |
| Q-17 | What review covers |
| Q-18 | Where the site belongs |
| Q-19 | GitHub scope, and what lifts the pause |
| Q-20 | What "fine proceed" approved |
| Q-21 | Other work while waiting for an answer |
| Q-22 | The order of Anthropic, client and approval |
| Q-23 | Test-first for non-code work |
| Q-24 | The order for building the enforcement framework |
| Q-25 | Who catches the main agent |
| Q-26 | Approval to install a hook |
| Q-27 | Stop versus tell |
| Q-28 | When a third round fails |
| Q-29 | Who reviews |
| Q-30 | Who calls the jury, and its models |
| Q-31 | How often the periodic checks run |
| Q-32 | Gallant, Druid and the order |
| Q-33 | Domains and Cleric |
| Q-34 | Work before the MVP definitions of done exist |
| Q-35 | Which failure to replay; what counts as "verified" |
| Q-36 | The measure of "reliable"; the smallest proof |
| Q-37 | Terms to define |
