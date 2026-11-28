# 1-on-1 prep: Andre and Elijah, Thu 2026-10-22, 3:00–3:25pm ET [Outlook: 1-on-1 with Andre & Elijah]

Tag key: `W/` = `~/squire/research/week-2026-10-15/`, `C/` = `~/squire/research/confluence/`, `M/weekly` = `~/squire/data/meetings/ec9a8708d0502d81/` (Weekly PM & KITT, Oct 21), `M/ui` = `~/squire/data/meetings/80781442b3f52a6c/` (Policy UI walkthrough, Oct 21), `Demo` = today's PI Weekly Demo transcript (read live from Teams, not saved). `L0015` = transcript line id.

## 1. TL;DR

- This morning KITT's Policy page was shown at the PI Weekly Demo: one built-in rule, results, versions. [Demo 00:04:16–00:12:28]
- On Oct 21 KITT lost the Unit of Work to an unnamed team. What KITT still owns in the Fact Store is unclear. [W/team-kitt.md L69, L89]
- Slice 1 scope is still moving (one policy or two?). [W/2030-policy-engine-pm.md L38; Demo 00:05:12]

## 2. The big picture

- **Planview** keeps customer data in older products, AdaptiveWork and Portfolios. Each is a "system of record" (the official copy). [C/8657993850.md L63]
- **Portfolio Intelligence ("2030")** is the new product. Customer research says decisions get made outside the tools, and outcomes often go unverified. [Demo 00:02:27]
- **Slice 1** is the first build increment. For policy, it ends once evaluation results are on screen. [M/weekly L0010; M/ui L0138]
- **KITT owns Policy**: a rule that checks data and only warns. The first rule says every in-scope initiative should link to an outcome. It never blocks work or changes data. [C/8948940802.md L20–33; Demo 00:00:46, 00:12:28]
- **Eric says KITT will build the new Fact Store (not decided)**. It's also called the Mutation Store: the one place every change gets written and kept. [C/8657993850.md L2; W/2030-policy-engine-arch.md L26; #team-kitt, Eric, Oct 21, W/team-kitt.md L76]
- **The Unit of Work is leaving KITT.** It collects one batch of changes, runs the rules, then saves everything at once. [W/2030-policy-engine-arch.md L27; #team-kitt, Elijah, Oct 21, W/team-kitt.md L69]

```mermaid
flowchart TD
  PV[Planview] --> PI["Portfolio Intelligence (2030)"]
  PI --> S1["Slice 1: first build increment"]
  S1 --> K[Team KITT]
  K --> POL["Policy: checks data, warns"]
  K --> FS["Fact Store: records every change (KITT per Eric, not decided)"]
  FS -.->|"moving to another team (Oct 21)"| UOW["Unit of Work: saves a batch of changes at once"]
```

## 3. What happened while you were out (Oct 15–22)

- **Oct 22, Bhavin (PI Weekly Demo):** showed the Policy page, built on PVDS. It has one "outcome alignment" policy, a daily or on-demand run, and versions. He thanked the KITT dev team. [Demo 00:04:16, 00:05:12, 00:07:27, 00:09:35, 00:11:59]
- **Oct 21 12:56, Bhavin:** "2 Hardcoded policies for the slice 1": POL1 (initiative with no outcome) and POL2 (outcome with no initiatives). [W/2030-policy-engine-pm.md L38]
- **Oct 21, Weekly PM & KITT:** Ryan Baumgardner demoed the UI. Eric offered a single-HTML version he'd made Oct 20 so Bhavin could record it. Elijah chose to show the current UI rather than rush. [M/weekly L0060, L0161–L0172, L0116]
- **Oct 21, UI walkthrough:** Slice 1 is one hard-coded policy, with no creating or editing. The design went back to "PV DS Classic" styling. [M/ui L0140, L0127, L0010]
- **Oct 21, #team-kitt:** Elijah: "A team is coming over to take the Unit of Work." He asked whether it blocks KITT, and Eric thinks not. Josh: "We lost UoW responsibility." [W/team-kitt.md L69, L75–76, L89]
- **Oct 20, Elijah:** added KITT to the Planview.Capabilities repo, which is needed for deployment. He also opened a "defining our team" LeanKit card. [W/2030-policy-engine-pm.md L19–20; W/team-kitt.md L44]
- **Oct 19–20:** Eric wrote "Fact Store – what is settled, and ten open questions". Shawn said he doesn't understand "where teams are at". [W/team-kitt.md L24, L55]

## 4. Your own work

- **No meeting action item names you.** [M/weekly extraction a1–a5; M/ui extraction a1–a4]
- **Unclaimed work:** Elijah proposed updating the UI to Wendy's new design before next week. No owner was named. [M/weekly L0223, L0225]
- **Open DM:** Ryan Baumgardner (TL; not "ryanB" in Slack, who is Ryan Niemeyer) agreed to sync. You asked him for a Confluence link and he hasn't sent it. [W/cross-slack-uow-and-andre.md L25; data/dashboard.json needs_you]
- **Possible ask:** Vinay (Cerebro team) wrote "Talk to Andre for snow pipe??". [W/cross-slack-uow-and-andre.md L15]
- You posted nothing in #team-kitt this week. You don't appear to be in the Fact Store architecture channel (search can't see it). [W/team-kitt.md L3; W/fact-store-channel-search.md L3]

## 5. Say-it-out-loud script

"I've caught up on the week. Policy was demoed this morning: one outcome-alignment rule with results and versions, all on PVDS. With the Unit of Work moving to another team, I'm not clear what KITT still owns in the Fact Store, or whether Slice 1 has one policy or two. Nobody owns the UI updates for Wendy's new design yet, and I'd like to take them."

## 6. Questions to ask Elijah

1. **Who takes the Unit of Work, and does that block us?** Why: Elijah asked on Oct 21, and only Eric answered. [W/team-kitt.md L75–76]
2. **What Fact Store work is still ours?** Why: Shawn said "part of" it is going, but nobody drew the line. [W/team-kitt.md L68]
3. **Is KITT's scope written down, for example on the LeanKit card?** Why: Josh says we must "invent some new stuff to care about". [W/team-kitt.md L44, L89]
4. **Slice 1: one policy or two?** Why: Bhavin wrote POL1+POL2, but today's demo showed one. [W/2030-policy-engine-pm.md L38; Demo 00:05:12]
5. **Can I own the Wendy-design UI updates?** Why: no owner was named. [M/weekly L0223]
6. **Can I get access to the Oct 20/21 Fact Store transcripts and Eric's page?** Why: the meetings weren't on your calendar, and the page 404'd for our tools. [W/meetings.md L21–22; C/INDEX.md L5]

## 7. Jargon decoder

- **Initiative**: the work item a policy checks. Example: each should link to an outcome. Official: *in-scope initiative*. [C/8948940802.md L22]
- **Outcome**: a declared goal with a yes/no measure of success. Example: Outcome Declaration epic. Official: *outcome*. [C/8863678481.md L26–30]
- **Policy**: a business rule that checks data and warns. Example: Outcome Alignment. Official: *Policy Engine*, never "Rule Engine". [C/8823668737.md L67–80]
- **Evaluation**: one run of a policy, giving Pass or Fail. Example: daily or on demand. Official: *policy evaluation*. [Demo 00:06:42, 00:07:27, 00:09:16; C/8948940802.md L18, L29]
- **Slice 1**: the first build increment. Example: stops at showing results. Official: *S1*. [M/weekly L0010; M/ui L0138; C/INDEX.md L6]
- **Fact**: one recorded change that can't be deleted. Example: Josh says you can't "blow away" facts. Official: *fact*. [W/team-kitt.md L73]
- **Fact Store / Mutation Store**: the official record of every change. Example: ADR-0021. Official: *fact system of record*. [C/8657993850.md L2]
- **Unit of Work (UoW)**: one batch of changes, checked then saved together. Example: Aaron's 11-step flow. Official: *unit of work* (tracked in the UoW registry). [W/2030-policy-engine-arch.md L26–27]
- **BRE**: the engine that runs business rules on every write. Example: Shawn's parent/child rules question. Official: *Business Rule Engine*. [C/8657993850.md L53, L58; W/team-kitt.md L83]
- **Ontology**: the agreed shape of the data. Example: the policy reads only this, never raw source data. Official: *ontology*. [C/8863678481.md L22]
- **Capability**: a building block for one area of business logic. Example: the graph capability. Official: *capabilities layer*. [Demo 00:26:42]
- **PVDS**: Planview's shared UI components (inferred from how people use the term). Example: the policy grid. [M/ui L0010; W/meeting-chats.md L9]

## 8. Conflicts and unknowns

- **One policy or two.** Oct 21 meeting: "only one". Oct 21 Slack: POL1+POL2. Oct 22 demo: one. Newest is the demo. [Judgment] A demo isn't a scope decision. [M/weekly L0015; W/2030-policy-engine-pm.md L38; Demo 00:05:12]
- **Versions and the run button.** Oct 21: new versions are "not in the slice one", and Elijah said the run screen isn't needed. Bhavin also said on Oct 21 that users can rerun evaluations manually in Slice 1. Today's demo showed both. [M/ui L0127, L0138; W/team-kitt.md L97; Demo 00:07:47]
- **Fact Store ownership.** Eric: "we'll build this new fact store". Darren: "if we lose FS and Policy". Neither is a decision. [W/team-kitt.md L76, L91]
- **Your dates.** Your out-of-office entry ends Oct 20 or 21, and call records list you in both Oct 21 meetings. [W/meetings.md L1, L6, L10–11]
- **Not found in anything we could read:** the team taking UoW, who owns notifications. **Couldn't read:** Eric's page (404), the LeanKit "defining our team" card. [W/cross-slack-uow-and-andre.md L19; C/INDEX.md L5; W/team-kitt.md L100]
- **Partly answered:** Shawn asked about Planview.Templates on Oct 21. Today Vince announced .NET template packs (alpha). [Inference] These may be the answer. [W/team-kitt.md L104; Demo 00:32:16]
