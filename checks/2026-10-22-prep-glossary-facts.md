# Facts gate: glossary (site/glossary.html)

Auditor: agent 15a-haiku-audit-facts-glossary (Haiku 5.5). Date 2026-10-22. Review only. No site file edited. Generator read: agents/09-sonnet-build-glossary/build_glossary.py.

## Verdict: FAIL (DO-NOT-SHIP on facts)

- 53 sourced cards, 63 footnoted references checked. SUPPORTED 39, OVERSTATED 22, WRONG 2.
- Every quote is found verbatim in the local source copies (0 misquotes). The failures are in the meaning text: dropped hedges, PROPOSED ADR status not shown, dropped speakers, 'Nothing more in our docs' claims that the sources contradict.
- Start with these 15: 8 OK, 2 OVERSTATED, 5 WRONG.
- Sample of 20 'Not in our docs' terms: 5 have a real definition or partial definition in our sources that the page misses (WRONG). 15 OK.
- Naming conflicts: 1 conflict note is probably wrong (NEMA is likely Nima). 2 real conflicts are missing (BRE vs Business Rule Engine; Fact Store alias).

Fix order: (1) drop 'Nothing more in our docs' on BFF and SemVer and show the sentences that define them; (2) restore PROPOSED / ADR-0020 status on all ADR-sourced cards; (3) restore hedges on policy version, policy condition, Policy ID; (4) restore dropped qualifiers on DORA, atomic check; (5) attribute speaker remarks (CTO, Insight Engine, NEMA, RKO); (6) widen truncated quotes (NIMA, GROUP, TENANT GROUP, WRE, HybridSolutions, LAUNCHER, outcome link); (7) add missed definitions (PlanView, Fact Store alias, AW, Clarizen Core, POL prefix, WorkPlan, hard-coded policy, PI expansion); (8) fix NEMA/Nima and add BRE/Business Rule Engine to conflicts.

Verdict key: SUPPORTED = claim says no more than the quote/source and hedges are kept. OVERSTATED = claim adds, drops a hedge or status, or drops a speaker. WRONG = claim false or source contradicts it. 'quote partial' = the claim is in the source but the displayed footnote quote does not show it.

## 1. The 53 sourced cards (every footnoted reference)

Source paths are local copies: confluence = ~/squire/research/confluence/<id>.md; transcripts = W/data/transcripts/<file>.json (id); meeting lines = ~/squire/data/meetings/<id>/lines.txt; Slack = ~/squire/research/week-2026-10-15/. Slack permalinks were not opened live; the local digest copies are the source named in the brief.

| # | Card | Ref | Verdict | Source checked | Note / fix |
|---|---|---|---|---|---|
| 1 | INITIATIVE | FG-108 | SUPPORTED | conf 8845590529 L20 (table row) | Quote is a table row; ok. |
| 2 | Policy Engine | FF-148 | SUPPORTED | conf 8823668737 L87 | - |
| 3 | Policy Engine | FF-149 | SUPPORTED | conf 8823668737 L89-91 | - |
| 4 | NIMA | FG-119 | SUPPORTED | conf 8845590529 L49 | Quote is only sentence 1. The claim's 'does not decide... band' is sentence 4 of the same paragraph. Fix: quote the full sentence. |
| 5 | Slice 1 | FC-008 | SUPPORTED | tx weekly-pm-kitt L0010 (Shawn Lacroix) | Hedge 'it says' kept. Ok. |
| 6 | policy version | FB-025 | OVERSTATED | tx pi-demo L0040 (+L0041) | Source says 'that will be stored... snapshot' (planned). Page drops 'will be' and states it as fact. Fix: 'Planned: each new version will be stored as a snapshot (Bhavin Patel, PI Weekly Demo 2026-10-22, L0040).' |
| 7 | Mutation Store | FF-075 | OVERSTATED | conf 8657993850 L2; status PROPOSED (L29) | ADR-0021 title, status PROPOSED. Page drops PROPOSED and the 'Establish' imperative. Fix: 'Proposed (ADR-0021): establish the Mutation Store as...'. |
| 8 | ACCEPTED (ADR status) | FG-071 | SUPPORTED | conf 8651669507 L17 (status legend) | - |
| 9 | atomic check | FF-162 | OVERSTATED | conf 8823668737 L169 | Source: 'can be performed'. Page: 'performed' (capability turned into fact). Fix: restore 'can be'. |
| 10 | Authority and Tolerance | FF-122 | SUPPORTED | conf 8773369857 L28 | Quote defines 'Authority' only. Card title says 'Authority and Tolerance'. Fix: relabel the card 'Authority' or add 'term in source: Authority'. |
| 11 | Authority and Tolerance | FG-125 | SUPPORTED | conf 8845590529 L59 | Trivial: page says 'the change', source says 'the proposed change'. Ok. |
| 12 | Authorization | FG-126 | SUPPORTED | conf 8845590529 L61 | - |
| 13 | Awaitable async action | FG-078 | OVERSTATED | conf 8651669507 L56; ADR-0020 status PROPOSED (L29) | Source is a PROPOSED ADR. Status not shown. Fix: add '(ADR-0020, status PROPOSED)'. |
| 14 | BFF | TQ-BFF | WRONG | conf 8593375236 L15 (+L97) | Card says 'Nothing more in our docs'. False: L15 says BFF is 'the legacy BFF... that previously connected the AdaptiveWork UI to the Core monolith'. Fix: show that sentence; drop 'nothing more'. |
| 15 | BRE | TQ-BRE | OVERSTATED | conf 8651669507 L85; ADR-0020 status PROPOSED | Quote is a PROPOSED ADR statement; author not shown. Fix: add ADR-0020 (PROPOSED) and author; add BRE vs Business Rule Engine to conflicts. |
| 16 | Business Rule Engine | FG-117 | SUPPORTED | conf 8845590529 L47 | - |
| 17 | CHAMPION (ADR status) | FG-070 | SUPPORTED | conf 8651669507 L15 (status legend) | - |
| 18 | Clean Architecture | FG-009 | SUPPORTED | conf 8593375236 L27 (table row heading) | Row heading is the term; the body defines it as applied in HybridSolutions. Ok. |
| 19 | components (not microservices) | FB-050 | SUPPORTED | tx pi-demo L0101 (Steffen Pingel) | Speaker's stance, attribution shown. Ok. |
| 20 | CTO | TQ-CTO | OVERSTATED | meeting f646a9 transcript.vtt L805 / lines.txt L158 (Alex Glabman) | Passing remark ('maybe she asks...') by Alex Glabman, not a definition. Speaker dropped and subject changed to 'Someone'. Fix: 'Alex Glabman, in passing: the CTO is trying to manage the entire technology organization and engineers.' |
| 21 | DETECT | FF-117 | SUPPORTED | conf 8773369857 L16 | - |
| 22 | DORA | FG-007 | OVERSTATED | conf 8593375236 L25 | Drops 'while still consuming code from it bidirectionally'. Omission makes DORA sound more independent than source. Fix: restore the clause. |
| 23 | DORA | FG-034 | SUPPORTED | conf 8594554901 L21 | - |
| 24 | DORA | FG-053 | SUPPORTED | conf 8621523015 L15 (sentence fragment in source is a full sentence) | - |
| 25 | Fan-on-write | FG-016 | SUPPORTED | conf 8593375236 L159 | 'modernized' comes from 'Each modernized service' in the same paragraph. Ok. |
| 26 | Fresh-memory mode | FG-081 | OVERSTATED | conf 8651669507 L68; ADR-0020 status PROPOSED | Same as FG-078: PROPOSED ADR, status not shown. Fix: add status. |
| 27 | Governance | FF-147 | SUPPORTED | conf 8823668737 L65 | - |
| 28 | GROUP | FF-080 | OVERSTATED | conf 8657993850 L61; status PROPOSED | Claim is in the same sentence as the quote, but the displayed quote shows only the back half. PROPOSED dropped. Fix: quote the full sentence and add PROPOSED. |
| 29 | HLPC | FG-047 | SUPPORTED | conf 8594554901 L100 | - |
| 30 | HybridSolutions | FG-002 | SUPPORTED | conf 8593375236 L15 | Quote shows the 'replacement for legacy BFF' clause only. 'modern API and UI layer' is in the same line. Fix: widen quote. |
| 31 | Insight Engine | TQ-Insight-Engine | OVERSTATED | meeting ff2e92 transcript.vtt L409 (Aaron Luther) | Speaker dropped. Fix: attribute to Aaron Luther. |
| 32 | LAUNCHER | FB-051 | SUPPORTED | tx pi-demo L0102 (Steffen Pingel) | 'chosen by tags' is in the same sentence but not in the displayed quote. Fix: widen quote. |
| 33 | Metaverse | FG-032 | SUPPORTED | conf 8594554901 L15 | - |
| 34 | NATIVE (estate rule state) | FF-132 | SUPPORTED | conf 8773369857 L192 | 'estate rule state' comes from the same paragraph's three-state list. Ok. |
| 35 | NEMA | TQ-NEMA | OVERSTATED | meeting bc6185 transcript.vtt L892 (Darren Martin) | Speaker dropped. Same sentence says 'Us talking about... Nima'. NEMA is probably a transcription of Nima (judgment). Fix: attribute to Darren Martin; add NEMA/Nima to conflicts. |
| 36 | Outcome Alignment Policy | FB-012 | SUPPORTED | tx pi-demo L0020 (tail) + L0021 (Bhavin Patel) | Claim's 'checks' is from L0020. Quote is a garbled fragment. Fix: quote L0020 tail + L0021. |
| 37 | outcome link | FF-184 | SUPPORTED | conf 8823668737 L994 | - |
| 38 | outcome link | FF-185 | SUPPORTED | conf 8823668737 L1000 | Quote cut mid-sentence at 'singular'. Full sentence has 'outcomeId field on the initiative'. Fix: quote to sentence end. |
| 39 | POL-001 | FG-134 | SUPPORTED | conf 8970436649 L17 | '(S1 - Policies, B3-1)' is in the same sentence. Ok. |
| 40 | POL1 | FA-054 | OVERSTATED | slack digest week-2026-10-15/2030-policy-engine-pm.md L38 | 'decided' comes from the digest's 'DECISION:' tag, not Bhavin's words. Fix: 'Slack post tagged DECISION in our digest: 2 hardcoded policies...'. |
| 41 | POL2 | FA-054 | OVERSTATED | same as POL1 | Same as POL1. |
| 42 | Policy | FF-121 | SUPPORTED | conf 8773369857 L28 | - |
| 43 | policy condition | FB-016 | OVERSTATED | tx pi-demo L0025 (Bhavin Patel) | Hedge 'it's like' dropped. Fix: 'Bhavin: "it's like a sets of rule that is defined"' (analogy). |
| 44 | Policy ID | FC-135 | OVERSTATED | meeting 80781442 lines.txt L23 (Bhavin Patel) | Hedge 'in a way' dropped. Ledger point is in the same passage. Fix: keep 'in a way'; quote L23 fully. |
| 45 | PROPOSED (ADR status) | FG-069 | SUPPORTED | conf 8651669507 L14 (status legend) | - |
| 46 | PV DS Classic | FC-122 | SUPPORTED | meeting 80781442 lines.txt L10 (Wendy Willard) | Ok. |
| 47 | Recurring, unconditional workflow behavior | FG-079 | OVERSTATED | conf 8651669507 L57; ADR-0020 PROPOSED | Same as FG-078. Fix: add status. |
| 48 | Rejectable mode | FG-080 | OVERSTATED | conf 8651669507 L67; ADR-0020 PROPOSED | Same as FG-078. Also omits the source's 'efficiency optimization, not the correctness mechanism' note. Fix: add status and that note. |
| 49 | RKO | TQ-RKO | OVERSTATED | meeting 61f8d4a2 transcript.vtt L112 / lines.txt L1 (unnamed 'Room - Pollock - ATX') | Unnamed speaker, garbled transcript. Fix: label 'unnamed speaker, transcript garbled'. |
| 50 | SCOTTY | FB-037 | SUPPORTED | tx pi-demo L0073 (Jordi Boehme) | 'described as different from agent harnesses' is in the same sentence. Ok. |
| 51 | SCOTTY | FB-039 | SUPPORTED | tx pi-demo L0080 (Jordi Boehme; context L0079) | - |
| 52 | SemVer | TQ-SemVer | WRONG | conf 8621523015 L98 | Card says 'Nothing more in our docs'. False: L98 says 'MAJOR marks breaking changes, MINOR backward-compatible additions, and PATCH fixes.' Fix: show that sentence. |
| 53 | TENANT | FF-081 | OVERSTATED | conf 8657993850 L61; status PROPOSED | Source sentence is 'a tenant is a Customer x Environment (identified by EnvSelector, Application~TenantId)'. PROPOSED dropped. Fix: add PROPOSED; quote the full sentence. |
| 54 | TENANT | FF-082 | OVERSTATED | conf 8657993850 L61; status PROPOSED | PROPOSED dropped. Fix: add PROPOSED. |
| 55 | TENANT GROUP | FF-083 | OVERSTATED | conf 8657993850 L61; status PROPOSED | Displayed quote is only 'which is out of scope for this ADR'. The definition ('distinct from PvAdmin's Tenant Group (e.g. Production / Sandbox)') is in the same sentence. PROPOSED dropped. Fix: quote the full sentence; add PROPOSED. |
| 56 | UNKNOWN (result) | FF-159 | SUPPORTED | conf 8823668737 L199 | - |
| 57 | UPnP | FG-008 | SUPPORTED | conf 8593375236 L26 (table row heading gives the expansion) | - |
| 58 | UPnP | FG-054 | SUPPORTED | conf 8621523015 L19 | - |
| 59 | UPnP | FG-055 | SUPPORTED | conf 8621523015 L28 | - |
| 60 | Virtual actor (grain) | FG-033 | SUPPORTED | conf 8594554901 L19 | - |
| 61 | WBS | TQ-WBS | OVERSTATED | conf 8593375236 L150 (GraphMetadata row) | Mention only: 'Owns the Work Breakdown Structure (WBS)' describes GraphMetadata. No meaning of WBS. 'Defined' status overstated. Fix: label 'name only, mentioned in GraphMetadata row'. |
| 62 | WRE | FG-121 | SUPPORTED | conf 8845590529 L51 | 'not the authoritative business decision' is sentence 3 of the same paragraph; quote shows sentence 1 only. Fix: widen quote. |
| 63 | WRE | TQ-WRE | SUPPORTED | conf 8651669507 L65 | Expansion inside a task sentence. Used only for the expansion. Ok. |

Quote check: all 54 non-TQ facts' quote_verbatim strings were found in the local source copies after stripping ** and normalising whitespace (script: verify_quotes.py in the auditor scratchpad). Term quotes TQ-* were grep-checked the same way (all found).

## 2. Start with these 15

| Card | Status on page | Verdict | Evidence | Fix |
|---|---|---|---|---|
| INITIATIVE | Defined | SUPPORTED | conf 8845590529 L20 | - |
| PlanView | Not in docs | WRONG | terms.json definition_quote 'PlanView is a set of core products that establish strategy to delivery kind of systems of record' = meeting 61f8d4a2 lines.txt L1 (unnamed speaker, 'Room - Pollock - ATX'). Builder rated it weak, but it is a plain definition sentence. | Add as Defined with 'unnamed speaker, transcript'. |
| ADR | Not in docs | SUPPORTED | No 'Architecture Decision Record' text in squire sources (grep = 0). Absence confirmed. | - |
| Portfolio Intelligence | Not in docs | WRONG | conf 8823668737 L873 'Portfolio Intelligence (PI) page'. Same pattern as BFF/WBS, which the page treats as 'Defined: full name only'. Inconsistent rule. | Show as 'full name only' like BFF, with L873. |
| KITT | Not in docs | SUPPORTED | grep 'KITT is', 'KITT (', 'KITT stands' in facts.json and squire sources = 0. Only uses (74 mentions). | - |
| Policy Engine | Defined | SUPPORTED | FF-148, FF-149. | - |
| NIMA | Defined | SUPPORTED | FG-119 (quote partial, see table). | Widen quote. |
| PI | Not in docs | WRONG | Same as Portfolio Intelligence (conf 8823668737 L873). Page note 'no source states PI stands for...' is true only for 'stands for'; the page treats BFF's expansion as a definition. | Show as 'full name only'. |
| Slice 1 | Defined | SUPPORTED | FC-008. | - |
| Fact Store | Not in docs | WRONG | week-2026-10-15/2030-policy-engine-arch.md L26 (aluther): 'FACT STORE (aka mutation store)'. FA-019 claim_plain says 'also called the mutation store'. The page puts this only in conflicts, not on the card. | Add 'also called the mutation store (aluther, Slack)' to the card. |
| policy object | Not in docs | WRONG | Partial definitions in sources: conf 8773369857 L16 'evaluation is deterministic against a structured, human-confirmed policy object'; L192 'holds the policy objects'. Description, not a full definition. | Add as partial, with L16. |
| policy version | Defined | OVERSTATED | FB-025 (see table; hedge 'will be' dropped). | Restore 'planned'. |
| Unit of Work | Not in docs | SUPPORTED | Only uses in facts (FA-142 etc.). The only definition is in ~/Documents/jackson-richards/drafts/2026-10-22-elijah-1on1-prep.md L70 (user draft, not a listed source). | Question: may drafts count as a source? Kept as Not in docs. |
| Mutation Store | Defined | OVERSTATED | FF-075 (PROPOSED, ADR title). | Add PROPOSED. |
| initiative owner | Not in docs | SUPPORTED | Role mentions only (conf 8823668737 L95 'notify the initiative owner'). No definition. | - |

Start-15 pick rule replicated from terms.json counts: same 15 names as the page. Rule is applied correctly.

## 3. Sample of 20 'Not in our docs' terms

Method: the 270 not-in-docs cards, sorted as terms.json order, every 13.5th term (systematic, not cherry-picked). Checked each in facts.json (claim_plain and quote_verbatim) and terms.json definition_quote; every hit was then read in its source file.

| Term | Verdict | Evidence | Fix |
|---|---|---|---|
| PlanView | WRONG | terms.json definition (see Start-15). | Add. |
| UX | SUPPORTED | terms.json quote is a sentence about Figma mockups, not a definition. facts hits are usage. | - |
| POL | WRONG (partial) | FC-142, Bhavin Patel, meeting 80781442 L33: the 'POL' prefix on an ID tells a human which entity the ID refers to. Partial meaning of the prefix. | Add as partial (Bhavin Patel). |
| Finance Director | SUPPORTED | No facts or terms hits. | - |
| GitHub | SUPPORTED | FA-246 is a list of links, not a definition. | - |
| Policy Mgmt | SUPPORTED | Figma page name and walkthrough only. | - |
| WorkPlan | WRONG (partial) | conf 8593375236 L117 'Services.Workplan | WorkPlan abstraction layer ... exposes WBS data'. Definitional row. Also L215 'WorkPlan (WBS)'. | Add as partial, with L117. |
| hard-coded policy | WRONG (partial) | FC-221, Elijah Manor, meeting 80781442 L140: 'because it's hard-coded, there's no way to create a new one' and 'no new version can be created in slice one'. Partial meaning. | Add as partial (Elijah Manor). |
| write lane | SUPPORTED | FF-079 describes a per-tenant serialised write lane in use. Usage, not a definition. | - |
| gRPC | SUPPORTED | No hits. | - |
| strategic hierarchy | SUPPORTED | FE-210 'Recipe example' is usage. | - |
| deterministic rule | SUPPORTED | Only 'evaluation is deterministic...' (conf 8773369857 L16), a property of evaluation, not a definition of the term. | - |
| funding-to-objective link | SUPPORTED | No hits. | - |
| nService | SUPPORTED | No hits. | - |
| S3 | SUPPORTED | No hits. | - |
| JSONB | SUPPORTED | terms.json 'JSONB is schemaless' is a property statement (conf 8657993850 L77). | - |
| ResourceLoad | SUPPORTED | No hits for exact spelling. Spaced 'Resource Load' is usage only (FG-005, FG-045). | - |
| DFSA | SUPPORTED | No hits. | - |
| RDS Proxy | SUPPORTED | FA-008 says it is not needed now. Usage, not a definition. | - |

Sample result: 5 of 20 WRONG (PlanView, PI, POL, WorkPlan, hard-coded policy). 15 SUPPORTED as 'no definition found'.

Beyond the sample, found while checking the 270 terms.json definition quotes that the page excludes as 'weak' (each needs a decision):

- AW: WRONG. conf 8593375236 L114 'AW is the identity provider — tokens originate in AW and are consumed by Advisor'. Full definition, excluded as weak.
- Working Memory: WRONG. conf 8651669507 L100 'Working Memory is transient and torn down at quiescence...'. Full definition in terms.json, not on the page.
- Clarizen Core: partial. facts FG-011 'Clarizen Core (legacy) is the source of truth for all writes' (conf 8593375236 L83); alias 'Clarizen Core (Legacy Monolith)' at L44.
- AdaptiveWork: alias. conf 8621523015 L34 'AdaptiveWork (Clarizen)'. Not on the card, not in conflicts.
- OLAP: partial, and a facts.json error. FF-103 'Cross-tenant analytics belong to Data Fabric (OLAP)'. FD-494 claim_plain says 'OLAP: a distributed data warehouse...' but its quote_verbatim is 'Snowflake, because it is a distributed data warehouse for big data.' The claim misattributes Snowflake to OLAP. Do not use FD-494 for OLAP. Fix in facts.json (not a site file).
- ET: time-zone meaning 'ET = UTC-4' appears only in the tool-written header of week-2026-10-15/meeting-chats.md L1. Not a human source; note only.

## 4. Names used for the same thing? (conflict notes)

- Policy Engine / Business Rule Engine / Rules Engine / WRE: quotes are accurate (FF-148, FG-117, FG-121, FF-150). The FF-150 hedge 'Avoid: Rule Engine. Rules and Policy Engine.' is shown. 'Rules Engine' is used in conf 8773369857 L332 and AQDvCgI L294 with no definition: the page's 'no source defines it' is correct. OK.
- PI two expansions: OK. The '(2030)' is a meeting title in meeting-chats L25, not an expansion, as the page says. OK.
- Fact Store / Mutation Store: quotes OK (FA-019 aluther, FF-075 ADR PROPOSED, FA-121 Niemeyer). OK. Missing: the alias is stated on the card (see Start-15).
- NEMA: MISLEADING. The page presents NEMA as its own term with 'the transcript's spelling'. The same Darren Martin sentence (meeting bc6185 L178, transcript.vtt L892) says 'when we were looking at Nima and Nima having that... NEMA is storing what you can do against a particular entity'. NIMA's card says Nima provides access authorization (conf 8845590529 L49). Probable transcription error for Nima [Judgment]. Fix: add a conflict row 'NEMA / Nima (probably the same; transcript spelling)' and attribute the quote to Darren Martin.
- MISSING: BRE vs Business Rule Engine. conf 8651669507 L85 'The BRE is the sole authority...' and conf 8845590529 L47 'The Business Rule Engine is the synchronous runtime...'. The page has separate cards and no conflict note. Fix: add a row.
- MISSING: 'Policy Engine (Governance Control Plane)' alias (conf 8773369857 L2 title). Fix: add to the Policy Engine row.
- MISSING: AdaptiveWork (Clarizen) and Clarizen Core (Legacy Monolith) aliases. Fix: add rows.
- UoW / UOW / ADRs spelling aliases: handled by the builder but not shown in the conflict list. Fix: optional row.

## 5. What I tried to break

- Quotes: every quote_verbatim and TQ term quote was grepped in the local copies after normalising ** and whitespace. All found. A verbatim quote can still mislead, so I then read ±2 lines around each cited line for all 'OVERSTATED' and 'partial' cases.
- Hedges and status: compared each claim's hedge with facts.json hedge field and with the source sentence. ADR-0020 (conf 8651669507 L29) and ADR-0021 (conf 8657993850 L29) are both status PROPOSED.
- Speakers: checked the speaker for each transcript/meeting quote (transcript JSON / transcript.vtt). Four speaker-dropped remarks found (CTO, Insight Engine, NEMA, RKO).
- 'Nothing more in our docs' claims: grepped the defined term in all squire sources. Two are false (BFF, SemVer).
- Absence claims (Not in docs): grepped each sampled term in facts.json and terms.json and definitional patterns in squire sources. Absence claims for KITT, ADR, Unit of Work, initiative owner held.
- Start-15 pick rule: reran the rule over terms.json counts. Same 15.
- Not tried: live Slack permalinks and live Confluence (not opened in a browser); the local copies are the source of record per the brief.

## Questions

1. Should expansion-only ('Portfolio Intelligence (PI)', 'Backend-for-Frontend') count as 'Defined'? The page does it for BFF/WBS/SemVer and not for PI. Pick one rule. Fix: decide, then apply to PI.
2. NEMA: confirm with Darren Martin whether 'NEMA' means Nima. Fix: ask him, or label the card 'probably Nima'.
3. Should ADR-status PROPOSED be shown on every ADR-sourced card (22 refs)? Fix: yes, add '(ADR-00xx, PROPOSED)' to each.
4. May the user's draft (drafts/2026-10-22-elijah-1on1-prep.md) count as a source for Slice 1 and Unit of Work? Fix: no, unless added to the source list.
5. facts.json FD-494 misattributes Snowflake to OLAP. Fix: correct it in facts.json (outside the site; Opus or the facts agent).

## Skill gaps

None for this gate. No training knowledge used for any fact. Nothing was fetched from the web.

Receipt: W/docs/reviews/glossary/facts.md (copied to jackson-richards/checks/2026-10-22-prep-glossary-facts.md).
