# Battery definition, piece 1 of 6: identity and purpose (DRAFT v4, unconfirmed)

## How to read every piece
- Each clause gives a plain restatement, then "Source:" with the client's exact words. The restatement adds no condition, limit or exception beyond its source. Where one would be needed, there is a question (Q) instead.
- Labels:
  - (mine): an agent's word or reading. None appears as a rule.
  - PICKED: an option written by an agent that the client chose. The choice is his; the words are the agent's.
  - RELAYED: words known only through an agent's or note-taker's record (summaries, note lines, rule text written from his words).
  - [...]: text left out of a quote.
- Source keys:
  - R = rulings.md
  - HW = his-words-all.md
  - AG = AGENTS.md
  - DIR = 2026-11-11 client directions
  - U = USER-MESSAGES (U204+ = supplement)
  - T1–T5b = Codex threads (#n = message order)
  - DEC = Claude client decisions
  - CJ = Claude juror chat 2026-11-18
  - Router = skill-router intent file
  - Interview = 2026-11-05 review-train interview log
- Where to check: verbatim originals are in sources/verified-originals.md. Every other key can be checked only against its excerpt in sources/harvest-*.txt.
- Every Q is asked later, one at a time, with researched options and no answer suggested.

## 1. Name and identity
1.1 The system's formal name is Battery, written with a capital B. Source: HW 2026-10-31: "Battery is to be capitalized. It's a formal name of the system."
1.2 Rubrix is deprecated in favor of Battery and is not used going forward, though useful information may be taken from it. Sources: HW 2026-10-22: "rubrix will be deprecated in favor of battery." R12: "We can extract useful information, but we're not utilizing rubrix going forward." AG 2026-11-06: "rubrics should not be anywhere in which an agent can be thwarted by its deprecated directives."
1.3 Battery was started over to align with the client's team, KITT. Sources: R70: "Web Lightning is no more. My team is now Kit. That's why we are starting over with battery, because it will be aligned to that." R13: "its KITT not Kit (thats a voice note error)."
   - Q-1: should Battery be rebuilt from scratch in a new folder, or should the existing Battery be overhauled? You asked this in T2 #20 and T5b #2; no answer from you was found.

## 2. Purpose
2.1 Battery is the harness that all work on this laptop goes through, so that the work inherits its rules. Sources: R89: "Battery is the harness within which all work on this laptop will go in order to inherit harness rules". AG 2026-11-09: "all LLM action happens within the Battery harness".
2.2 The aim is to make Battery reliable enough, not to make agents reliable. Sources: DIR: "i aim to not make agents reliable but to make Battery reliable enough". U178: "Because agents cannot be trusted."
2.3 Battery is defined and refined through strategy and methodical, deterministic planning up front, so that less time goes to correcting avoidable, repeated issues afterwards. The client would rather spend tokens on planning than on implementation and review. Source: DIR: "define and refine as much as we can via strategy and methodical deterministic planning upfront, so that we spend less time correcting iteratively avoidable and repetitive issues, after the fact. i would rather the token spend during the planning phases than in the implementation and review phases."
2.4 Weak points are found ahead of time, so that agents get through implementation and review with minimal issue. Source: DIR: "find the PoFs, weak points, weak links, gaps, inconsistencies, conflicts, redundancies, friction points, ahead of time so that agents can glide through implementation and review phases with minimal issue."
   - Q-2: what tells an agent that planning is finished and implementation may start?
2.5 Workflow orchestration makes what the client gives one agent be done the same way by every agent, along the same rails. Source: HW 2026-11-03: "workflow orchestration is how we ensure that what I give an agent is what every agent does deterministically. The output should be relatively the same no matter the input. It should work along the same rails."
   - Q-3: how close is "relatively the same"?
2.6 Honesty and reliability. These quotes point different ways, and this draft does not reconcile them:
   - T4 #1: "I'm not asking to make it honest, because it's not possible. I need something that restricts it so that all it can do is be reliable."
   - U178: "This is what must be imbued as the sole piece of battery. Because agents cannot be trusted. So therefore the battery harness must be a direct attack on the lies."
   - U179: "You force agents to be honest by making it impossible to lie."
   - U180: "Get as close to it as possible. I'm not asking you to promise me, but I'm going to ask you to promise me that you get as close as probabilistically possible."
   - Q-4: which of these governs Battery, or how do they fit together?
2.7 The standard the client wants is one where he does not have to constantly monitor agents' output. Source: T5 #91: "that standard is where I don't have to constantly monitor the output of work from agents who are notoriously known for needing a human constantly in the loop because of their ability to create a mess and call it done."
2.8 The client asked how to implement a proven standard that all agents work from, taking a problem or prompt from receipt to completion. Source: T5 #88: "I need to know what works, what has proven to work, and how do I implement it so that it is the standard that all agents work from in order to take a problem and/or a prompt from reception to completion."
2.9 A self-improving system: it learns from what goes wrong, fixes the root issue so that a similar incident does not recur, and documents the fix. Sources: T5b #5: "You're missing a bit about a self-improving system, learning from the things that go wrong to fix, make corrections to never have a similar incident occur again by fixing the root issue and then documenting that." DIR: "anything that we fail on, we log, document, triage and use to fine tune Battery into the most perfect (in my opinion as in what works best for me) design possible."
   - Q-5: your records differ on timing. How much self-improvement belongs in Battery's first version?
     - T5 #5 (2026-11-11): "Self-improvement model aside, because that is a future idea that needs dedicated deliberation."
     - T5b #5 (2026-11-13): "It is learning and self-improving."
     - T2 PICKED (2026-11-14): "Record verified lessons in MVP; demonstrate reuse afterward."
2.10 Agents building Battery work under Battery's direction, not their defaults. Source: U006: "agents are building Battery as agents working under the direction of Battery, not their defaults. They are to be following the protocols of Battery in order to make Battery come to fruition."
   - Q-6: until a Battery protocol exists for a step, what do agents follow?
2.11 What the client is building: the infrastructure, framework, philosophy, methods and workflows that agents work within to get things done to his standard. Source: T5 #91: "I'm trying to build the infrastructure, the framework, the philosophy, the methods, the workflows. I'm trying to build that ecosystem within which agents can work in order to get things done to my standard."
2.12 The effort is meant to reduce the errors agents can introduce into Battery because of their root faults. Source: DIR: "this should all be in the effort to reduce the amount of error agents can introduce into Battery and its internals due to their root faults."
2.13 Work should be as frictionless for agents as getting the expected output is for the client. Sources: HW 2026-11-03: "It should be as frictionless as possible for agents to do their job as it is for me to get the type of output out of an agent that I am expecting at all times." U187: "Make all of your processes as frictionless as possible so that we don't have hiccups in your ability to do the steps."
2.14 The word "perfect" is used two ways:
   - T5b #2: "perfect simply means that it's a systematic, predictable, deterministic process from start to finish. One thing triggers the next."
   - U181: "I don't expect perfection, but I expect excellence."
   - Q-7: is a perfect process (T5b #2) required, while perfect output (U181) is not?
