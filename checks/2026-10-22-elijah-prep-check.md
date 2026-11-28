# Fact-check receipt: Elijah 1-on-1 prep brief

- Date: 2026-10-22
- Target: /Users/andre.richardson/Documents/jackson-richards/drafts/2026-10-22-elijah-1on1-prep.md
- Checker: independent agent (read-only; brief not edited; nothing sent)
- Sources opened: ~/squire/research/week-2026-10-15/{team-kitt, 2030-policy-engine-pm, 2030-policy-engine-arch, meetings, cross-slack-uow-and-andre, fact-store-channel-search, meeting-chats}.md; ~/squire/research/confluence/{8657993850, 8948940802, 8863678481, 8823668737, INDEX, 9012248583}.md; ~/squire/data/meetings/{ec9a8708d0502d81, 80781442b3f52a6c}/{lines.txt, extraction.json}; ~/squire/data/dashboard.json; the live PI Weekly Demo transcript (Teams, 2026-10-22 14:00Z); Outlook event "1-on-1 with Andre & Elijah".
- Note on names: in Slack, "ryanB" is Ryan Niemeyer (team-kitt.md L3). In the brief, "Ryan B" means Ryan Baumgardner (the TL). The transcript does name Baumgardner as the speaker at M/weekly L0060, but readers may mix the two up.

| # | Section | Claim excerpt | Tag | Verdict | Note / fix |
|---|---|---|---|---|---|
| 1 | Header | Thu 2026-10-22, 3:00–3:25pm ET | none | SUPPORTED (untagged) | The Outlook event runs 19:00–19:25Z, which is 3:00–3:25 EDT. Fix: add tag `[Outlook: 1-on-1 with Andre & Elijah]`. |
| 2 | Legend | M/weekly = Weekly PM & KITT Oct 21; M/ui = Policy UI walkthrough Oct 21 | n/a | SUPPORTED | Matches meeting_title and meeting_date in extraction.json. |
| 3 | 1 TL;DR | Policy page shown company-wide: one built-in rule, results, versions | Demo 00:04:16–00:12:28 | PARTIAL | The rule, results and versions are all in that range. "Company-wide" is an overstatement: this was the PI (2030) Weekly Demo, not a company all-hands. Fix: "shown at the PI Weekly Demo". |
| 4 | 1 TL;DR | Oct 21 KITT lost UoW to unnamed team; FS ownership unclear | W/team-kitt L69, L89 | SUPPORTED | |
| 5 | 1 TL;DR | Slice 1 scope moving (one or two policies) | pm L38; Demo 00:05:12 | SUPPORTED | |
| 6 | 2 Big picture | AdaptiveWork and Portfolios are systems of record | C/8657993850 L59 | PARTIAL | Wrong line. L59 is about the calculation store. The fact is at L63 ("Today AdaptiveWork (Oracle) and Portfolios (SQL Server) are the systems of record"). Fix: cite L63. |
| 7 | 2 | Decisions made outside tools; "nobody checks outcomes" | W/meetings L13; Demo 00:02:27 | PARTIAL | The demo says "outcomes are going unverified" and that many customers lack a good tracking practice. "Nobody" is an overstatement. W/meetings L13 only supports the meeting name. Fix: "outcomes often go unverified". |
| 8 | 2 | Slice 1 = first build increment; ends when results show | M/weekly L0010; M/ui L0138 | SUPPORTED | |
| 9 | 2 | KITT owns Policy; warn-only; never blocks or changes data | C/8948940802 L20–33 | PARTIAL | The policy facts are at L20–33. The page never says KITT owns it. Fix: add `[Demo 00:00:46 "policy work from the kit team"; 00:12:28]`. |
| 10 | 2 | "KITT is building the Fact Store" | C/8657993850 L2; arch L26; team-kitt L76 | PARTIAL | L2 and L26 support the definition and the "Mutation Store" alias. KITT building it rests only on Eric's opinion at L76, and section 8 of the brief itself says this is "not a decision". Fix: "Eric says KITT will build the new Fact Store (not decided)". |
| 11 | 2 | UoW leaving KITT; batches changes, runs rules, commits once | arch L27; team-kitt L69 | SUPPORTED | |
| 12 | 2 | Mermaid diagram | none | UNTAGGED | It repeats the bullets above, so it inherits the overstatement in row 10. Fix: label the edge "KITT (per Eric, not decided)" or add a caption citing the bullets. |
| 13 | 3 | Oct 22 Bhavin: Policy page on PVDS, one policy, daily/on-demand, versions, thanked KITT | Demo 05:12, 07:27, 12:00 | PARTIAL | Everything is true, but the PVDS mention (00:04:16, 00:11:39) and versions (00:09:35–00:11:35) are not at the cited times. Fix: cite Demo 00:04:16, 00:05:12, 00:07:27, 00:09:35, 00:11:59. |
| 14 | 3 | Oct 21 12:56 Bhavin: POL1 + POL2 | pm L38 | SUPPORTED | Exact quote. |
| 15 | 3 | Ryan B demoed; Eric built single-HTML "for the recording"; Elijah chose current UI | M/weekly L0060, L0169, L0116 | PARTIAL | L0060 (Baumgardner) and L0116 hold. At L0169 Eric says he made the HTML "yesterday" and offered it as one option. The recording purpose comes from context (L0161–L0172). Fix: "Eric offered a single-HTML version he'd made Oct 20 so Bhavin could record it [M/weekly L0161–L0172]". |
| 16 | 3 | UI walkthrough: one hard-coded policy, no create/edit; PV DS Classic | M/ui L0140, L0127, L0010 | SUPPORTED | |
| 17 | 3 | #team-kitt: Elijah UoW quote; asked if blocks; Eric thinks not; Josh quote | team-kitt L69, L75–76, L89 | SUPPORTED | |
| 18 | 3 | Oct 20 Elijah added KITT to Planview.Capabilities; LeanKit card | pm L19–20; team-kitt L44 | SUPPORTED | Wording nuance: the source says "I'm adding our team in there now". |
| 19 | 3 | Oct 19–20 Eric's FS page; Shawn "where teams are at" | team-kitt L24, L55 | SUPPORTED | |
| 20 | 4 | No meeting action item names you | extraction a1–a5, a1–a4 | SUPPORTED | No item has Andre as owner. |
| 21 | 4 | Elijah proposed Wendy-design UI updates; no owner | M/weekly L0223, L0225 | SUPPORTED | Extraction item a5 has owner = null. |
| 22 | 4 | Open DM: Ryan B (TL) agreed to sync; link not sent | cross-slack L25; dashboard.json needs_you | SUPPORTED | Both confirm Ryan Baumgardner. See the name note above. |
| 23 | 4 | Vinay (Cerebro): "Talk to Andre for snow pipe??" | cross-slack L15 | SUPPORTED | |
| 24 | 4 | You posted nothing in #team-kitt; not in FS arch channel | team-kitt L3; fact-store-channel-search L3 | PARTIAL | The first half holds. Non-membership is only inferred from the channel not appearing in search, and the channel ID was not found. Fix: "You don't appear to be in the Fact Store architecture channel (search can't see it)". |
| 25 | 5 Script | All facts | n/a | SUPPORTED | Every fact maps to rows 3, 4, 5, 13 and 21. Once row 3 is fixed, avoid any "company-wide" wording in the script (it currently has none). |
| 26 | 6 Q1 | "you asked on Oct 21, and only Eric answered" | team-kitt L75–76 | UNSUPPORTED | Wrong person. Elijah asked at 09:37 (L75), and team-kitt L3 shows Andre posted nothing. Fix: "Elijah asked on Oct 21, and only Eric answered". |
| 27 | 6 Q2 | Shawn said "part of" it is going | team-kitt L68 | SUPPORTED | |
| 28 | 6 Q3 | Josh: "invent some new stuff to care about" | team-kitt L44, L89 | SUPPORTED | |
| 29 | 6 Q4 | POL1+POL2 vs demo showed one | pm L38; Demo 05:12 | SUPPORTED | |
| 30 | 6 Q5 | No owner named | M/weekly L0223 | SUPPORTED | |
| 31 | 6 Q6 | "you weren't invited, and the page returns 404" | meetings L21–22; INDEX L5 | PARTIAL | The source says the meetings are "NOT on Andre's calendar", which is not quite the same as "not invited". The 404 is what the connector account got; Andre's own browser was not tested. Fix: "the meetings weren't on your calendar, and the page 404'd for our tools". |
| 32 | 7 | Initiative | C/8948940802 L22 | SUPPORTED | |
| 33 | 7 | Outcome: yes/no measure of success | C/8863678481 L26–30 | SUPPORTED | |
| 34 | 7 | Policy; Policy Engine, never "Rule Engine" | C/8823668737 L67–80 | SUPPORTED | |
| 35 | 7 | Evaluation: Pass/Fail; daily or on demand; "policy evaluation" | Demo 00:07:27 | PARTIAL | 00:07:27 covers daily/on-demand only. Pass/Fail is at 00:06:42 and 00:09:16. The official term is at C/8948940802 L18, L29. Fix: add those citations. |
| 36 | 7 | Slice 1: "first, smallest shippable piece"; Official S1 | M/ui L0138 | PARTIAL | L0138 supports only "stops at showing results". "Smallest shippable" is not in any source. "First build increment" is M/weekly L0010, and "S1" is C/INDEX L6. Fix: "the first build increment [M/weekly L0010]... Official: S1 [C/INDEX.md L6]". |
| 37 | 7 | Fact: can't be deleted; Josh "blow away" | team-kitt L73 | SUPPORTED | |
| 38 | 7 | Fact Store / Mutation Store; fact system of record | C/8657993850 L2 | SUPPORTED | |
| 39 | 7 | UoW; Aaron's 11-step flow; Official "UoW registry" | arch L27 | PARTIAL | The 11-step flow by aluther (Aaron) is at L26. "UoW registry" at L27 is a component in that flow, not the official name for a UoW. Fix: "Official: unit of work (tracked in the UoW registry) [arch L26–27]". |
| 40 | 7 | BRE runs business rules on every write | C/8657993850 L53, L58; team-kitt L83 | SUPPORTED | L88 is a clearer cite for the write pass. |
| 41 | 7 | Ontology: policy reads only this | C/8863678481 L22 | SUPPORTED | |
| 42 | 7 | Capability; capabilities layer; graph capability | Demo 00:26:42 | SUPPORTED | The graph capability itself is at 00:29:36. |
| 43 | 7 | PVDS (marked inferred) | M/ui L0010; meeting-chats L9 | SUPPORTED | |
| 44 | 8 | One policy or two: meeting "only one" / Slack POL1+POL2 / demo one | M/weekly L0015; pm L38; Demo 05:12 | SUPPORTED | "A demo isn't a scope decision" is a judgment; label it [Judgment]. |
| 45 | 8 | Versions not in S1; Elijah: run screen not needed; demo showed both | M/ui L0127; team-kitt L97; Demo 00:10:31 | PARTIAL | 00:10:31 covers versions only; the run button is at Demo 00:07:47 and 00:08:29. Also, M/ui L0138 has Bhavin saying the user "can rerun the evaluation manually" in Slice 1, so the run question was already in conflict on Oct 21. Fix: add Demo 00:07:47 and M/ui L0138. |
| 46 | 8 | FS ownership: Eric vs Darren quotes | team-kitt L76, L91 | SUPPORTED | |
| 47 | 8 | OOF ends Oct 20 or 21; in both Oct 21 calls | meetings L1, L6, L10–11 | SUPPORTED | |
| 48 | 8 | "Not written down": UoW team, KITT scope, Eric's page, notifications owner | cross-slack L19; INDEX L5; team-kitt L100 | PARTIAL | Eric's page is written down; we just can't read it. KITT's scope may be on LeanKit card 2525750680, which was never opened. Fix: "Not found in anything we could read: the team taking UoW, who owns notifications. Couldn't read: Eric's page (404), the LeanKit 'defining our team' card". |
| 49 | 8 | Shawn asked about Planview.Templates; Vince announced .NET template packs (alpha) | team-kitt L104; Demo 00:32:16 | SUPPORTED | Treating Vince's packs as Planview.Templates is [Inference]; label it as such. |

## Totals

| Verdict | Count |
|---|---|
| SUPPORTED | 32 (+1 untagged-but-verified header) |
| PARTIAL | 14 |
| UNSUPPORTED | 1 |
| UNCHECKABLE | 0 |
| UNTAGGED | 2 (header, which is verified true; Mermaid diagram) |

Total rows: 49. Wrong names or dates: one wrong person, in row 26 (Q1 says "you" but it was Elijah). No wrong dates found.

## Fixes applied (main session, 2026-10-22)
All 1 UNSUPPORTED, 14 PARTIAL and 2 untagged fixes were applied verbatim from this receipt, as were the Ryan full-name and Judgment/Inference label notes. Verified with a python replace (0 strings missing) and a grep showing the old text gone. The fixed version has not been re-checked.
