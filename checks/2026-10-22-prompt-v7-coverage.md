# Coverage audit: PROMPT.md (v7) vs ASKS-VERBATIM.md (A1-A12), 2026-10-22
Auditor: independent subagent, read-only on inputs. Read in full: ASKS-VERBATIM.md, PROMPT.md v7, checks/2026-10-22-prompt-v5-coverage.md. Newest ask wins.
Counts (58 atomic requirements): COVERED 49 · DILUTED 8 · MISSING 0 · CONTRADICTED 1.
v5 fixes: all 29 present in v7 (see section C). Three residuals noted.
Not verified by me: the 10x-Team SKILL.md contents (not opened). Claims about it are marked [NV].

## A. Requirement table
| Ask | Requirement | Verdict | v7 § | Fix |
|---|---|---|---|---|
| A1 | Use each named skill to build targeted skills (parked per A8) | COVERED | P2.1 | |
| A1 | Jargon/concepts must connect; never lost | COVERED | 0 | |
| A1 | Bird's-eye canopy | COVERED | 0, 9.2 | |
| A1 | TL;DR layman only | COVERED | 0, 11 style block | |
| A1 | Agents state only what onboarder needs, from PV+Confluence | COVERED | 0, P2.1 | |
| A1 | No filler, few words, enforced | COVERED | 6.3b | |
| A2 | "There is no WLU" | COVERED | 4 | |
| A2 | Prelim research; all resources; KITT focus | COVERED | 4 | |
| A2 | Skills live in this workspace | COVERED | P2.1 | conflict surfaced |
| A3 | Understand what he wants | COVERED | header | |
| A4 | All of the above; end goal Squire | COVERED | 0, P2 | |
| A5 | MVP; caught up and competent to speak | COVERED | 0, 12 | |
| A6 | Compare find-skills, cherry-pick now, merge later | COVERED | 3, P2.4 | |
| A6 | Find skills for design, typography, layout, interaction | COVERED | 3, 10 | |
| A6 | HTML uses charts AND diagrams | DILUTED | 9 | Only a diagram (canopy) and filters are specified; no chart page. Add to 9.4: "Timeline also shows a status-count chart (DECIDED/PLANNED/PROPOSED/OPEN/CHANGED) drawn only from facts.json." |
| A6 | Hands-on interaction for retention | COVERED | 9 end | |
| A6 | Plan in small partitions | COVERED | 11 | |
| A6 | Orchestrate in parallel | COVERED | 2 | |
| A6 | Subagents Haiku/Sonnet only | COVERED | 1.1, 13 | |
| A6 | Opus audits independently | COVERED | 6.7 | |
| A6 | Opus Playwright review then agents fix | COVERED | 6.7 (page), 6 site level | Site level says "Opus reviews the screenshots"; see C-res 2 |
| A6 | Skills/context/prompts/tokens for agents | COVERED | 3, 11 | |
| A6 | Periodic drift check-ins | COVERED | 11 | |
| A6 | Token measurement | COVERED | 11 | |
| A6 | Three pins used as specified | COVERED | 10 | palette path contradiction, see D7 |
| A7 | Efficiency; glossary of all terms; brand-new framing | COVERED | 8, 9.6 | gap rule limits definitions (A12 wins) |
| A8 | V1 = 6 pages (+ footnote References) | CONTRADICTED | 9 title, 12, 13 | See D2 |
| A8 | Timeline decided vs conceptual | COVERED | 8, 9.4 | |
| A8 | Team's and PV's path ahead | COVERED | 9.3 | |
| A8 | Vacation catch-up | COVERED | 0, 9.3, 9.4 | |
| A8 | Footnote > References page > source link | COVERED | 7 | |
| A8 | Footnote pattern recorded for Squire | COVERED | 7, P2.2 | |
| A8 | Practice piece excluded | COVERED | 9 | |
| A9 | 4:00 meeting; optimize time/accuracy | COVERED | 2 | |
| A10/A11 | Consolidate ALL prompts | DILUTED | line 3 | Header says A1-A11; A12 now exists. Replace line 3 with: "This consolidates every ask in ASKS-VERBATIM.md (A1-A12) and the standing rules." |
| A11 | Subagent independence + auditing/reviewing skills per page | COVERED | 1, 3, 6 | |
| A11 | Cohesion / thread survives agent death | DILUTED | 1.3, 5 | No re-dispatch rule. Add to 11: "If an agent dies or stalls, Opus launches a fresh agent with the same brief.md plus the dead agent's progress.md and output.md, and logs it in THREAD.md." |
| A11 | Deliver as asked "if not better"; requirements trace | COVERED | 0, 6, 12 | |
| SR | Labels [Sourced]/[Inference]/[Judgment]/[Unverified] | DILUTED | 1.4, 1.5 | v5 fix dropped "shown beside footnote". Add to 1.4: "Each reference on references.html shows its label: [Sourced] (source opened in this run) or [Judgment] (design choice only). [Unverified] items are never on the site; they go to questions-for-superiors.md." |
| SR | No training knowledge | COVERED | 1.4 | |
| SR | Idea first, terse | COVERED | 0, 11 | |
| SR | Separate-agent receipts in checks/, fail closed | COVERED | 1.2, 6 | path ambiguity, see D8 |
| SR | Synthesize, reuse | COVERED | 4, 8 | |
| SR | pv-arichards untouched | COVERED | 1.9, P2.5 | |
| SR | Unknowns queued, newest wins, hedges kept | COVERED | 1.7, 1.8, 5a | |
| A12 | find-skills/skill calls updated for Opus | COVERED | 3 | |
| A12 | Skill calls updated for agents (incl. find-skills for agents) | DILUTED | 3, 11 | No rule says whether agents may search for skills. Add to 11: "Agents never search for or install skills. If an agent needs a skill it lacks, it lists it under 'Skill gaps' in output.md; Opus runs zizi-skills:find-skills (CLI version recorded in skills/registry-search.md) and asks Andre before installing." Also §3 row: replace "pinned CLI version" with "CLI version recorded in skills/registry-search.md". |
| A12 | State file tree: where | COVERED | 5 | see D8 (move vs copy) |
| A12 | State file tree: how formatted | DILUTED | 5 | status.json, THREAD.md, usage.json, facts.json fields not specified except facts. Add to 5 Rules: "status.json = {phase, updated_at, pages:{slug:{state:'queued|building|auditing|live|blocked', audit_receipts:[paths], round}}, agents:{id:{role, model, state, budget_tokens, actual_tokens}}}. THREAD.md sections in order: Decisions (tagged), Change log, Check-ins, Token log, Design choices (layout/typography/interaction/palette). usage.json = {tokens, duration_s, model}. Machine state is JSON; human logs are markdown; no state lives only in chat." |
| A12 | State persisted to files, not memory | COVERED | 1.3, 5 | |
| A12 | No gap-filling by agents or Opus | DILUTED | 1.5, 11 | Rule exists but 5 sentences still require unsourced content; see section E |
| A12 | "Assume nothing" | COVERED | 1.5 | |
| A12 | Gaps become questions for superiors | COVERED | 1.5, 5a | wording, see D11 |
| A12 | Whether/how 10x-team is used | DILUTED | 3 | Answer given (partial use) but its reasons and its protocol description are unverified and the "handoff file" it says shapes 5 is absent from 5. Fix in D10 |

## B. Per-ask verdict totals
COVERED 49 · DILUTED 8 (charts, consolidate header, agent-death, labels, agent skill calls, tree format, no-gap-filling, 10x) · MISSING 0 · CONTRADICTED 1 (page count/scope).

## C. v5 fixes confirmation
All 29 present: skill compare+/deep-research (P2.1); canopy functions (9.2); style block (11); onboarder-only (0, P2.1); brevity 3b (6); no WLU (4); all-resources scope+limit (4); Squire goal (0); find-skills merge+audit (P2.4); typography (10); hands-on interaction (9); partitions (11); parallelism (2); independent Opus audit (6.7); Opus Playwright+fix loop (6.7); token calibration (11); 25%/10-min check-ins (11); interaction sheet binding (10); palette sampling (10); pin URLs (10); PV path equal weight (9.3); review skills (3, 6); "or better" (0, 12); requirements trace (6, 12); labels (partially, see A); no training knowledge (1.4); jackson-richards/checks path (1.2, 5, 6); fail-closed fallback (2); pv-arichards never (1.9, P2.5).
Residuals: (1) labels fix weakened (A). (2) Site-level Playwright: Opus only "reviews screenshots"; replace with "a full Playwright run (Opus runs it itself and reviews the screenshots)". (3) 10 still says "Light and dark themes" (D5).

## D. Internal contradictions and numbering errors in v7
D1. Line 3 "A1-A11" vs 5 tree "A1-A12". Fix in table.
D2. Page counts: 9 title "Pages (6 + References)" lists 8; 5 tree and 12 say 8; 2 schedule "Pages 2-6 + References" omits Questions; 13 "Add pages before the meeting" forbids the 8th page; Questions page was not in A8's approved scope. Replace: 9 title "## 9. Pages (6 + References + Questions = 8) [A7, A8, A12]"; 2 row "Pages 2-6 + References + Questions each go live..."; 13 "Add pages beyond the 8 in section 9 before the meeting."; add under 9: "Questions (Q) is added by Opus [OPUS] to satisfy A12 (gaps become questions for his superiors); flag it to Andre in one line. If he objects, fold it into Start Here."
D3. 11 "tasks/<id>/progress.md" vs 5 "agents/<NN-role-slug>/progress.md". Replace with "append progress to agents/<NN-role-slug>/progress.md after each step".
D4. Start Here at T+15 "built from the already-checked brief" vs 8 "Pages render from facts.json and terms.json only" and 1.4 footnotes need reference IDs that do not exist until T+40. Replace in 2 row T+15: "Start Here live and audited (built from the already-checked brief; footnotes point to brief receipts)"; add to 8: "Exception: Start Here is built from the checked brief. At T+40 its footnotes are re-mapped to facts.json IDs and it is re-audited."
D5. 10 "Light and dark themes, AA contrast" vs 6.5 (dark only if time allows) and v5 decision. Replace with "Light theme only for the 4:00 meeting, AA contrast. Dark theme is PART 2 [Judgment]."
D6. 12 "new-hire test finds zero unexplained terms" and 6.3 "added to the glossary or rewritten" vs 1.5 (undefined terms stay "Not in our docs; question queued"). Replace 12: "The new-hire test finds zero terms that are neither defined from a source nor queued as a question." Replace 6.3 tail: "Each one is rewritten from sources, added to the glossary with a sourced definition, or queued as a question. No definition is invented." Also 12 "glossary covers 100% of terms.json" is fine because queued terms count as covered.
D7. 10 palette sampling path is a /private/tmp scratchpad of another session; 5 says refs/ holds pins; persistence rule violated. Replace path sentence with "Sample from work/refs/palette.jpg (saved at T+0 from the pin)."
D8. Receipts: 5 `audits/<page>/*.md` and 6 `checks/` overlap; 5 "moved from drafts/" breaks references in existing receipts to drafts/. Replace: "audits/ holds raw gate outputs; checks/ holds one receipt per gate named 2026-10-22-prep-<page>-<gate>.md." and "ASKS-VERBATIM.md and PROMPT.md are copied to work/ (originals stay in drafts/)".
D9. 1.9 "Local only ... no Glean" vs 4 reading Teams via connector. Replace 1.9 first words: "Local output only (nothing published or sent)."
D10. 3 says 10x state protocol includes a "handoff file" per role and "shapes 5", but 5 has only _index.md per role. Replace in 3: "(a folder per role with _index.md and a status file, and [DISCOVERED] tags)" unless the SKILL.md confirms a handoff file; before keeping the stated reasons ("switches roles inside one context", "hard gate requires brainstorming"), have the T+0 Haiku read-out quote them from 10x-Team SKILL.md. Mark [NV] until then.
D11. 1.8 and 9.1 "Questions for Elijah" vs A12 "my superiors" and 5a. Replace 1.8 tail: "Unknowns go to questions-for-superiors.md, never guessed." In 9.1 write "top questions (from questions-for-superiors.md)". Elijah's role as a superior is not established in A1-A12.
D12. 6.7 "at most 2 rounds" has no failure outcome. Add: "If still failing after round 2, the page is not shown (section 2 fallback)."

## E. Sentences in v7 that fill gaps without a source
- 9.5 "what to ask them about": inferred unless a source says it. Replace with "their role as stated in sources; 'what to ask them about' only where a source ties them to a topic, otherwise 'Not in our docs; question queued'".
- 9.6 "KITT example -> level (company/product/team/engineering) -> related terms": invented classification. Replace with "plain meaning (from source) -> source's own example -> official term -> footnote; level and related terms only where a source states them."
- 9.1 "say-it-out-loud script": add "assembled only from footnoted facts, no new claims".
- 4 "Timeline window: Aug 1, 2026" and "Oct 15-22 (his vacation)": dates are not in ASKS A1-A12. Replace with "Window: earliest dated item in sources to today. Vacation dates: [cite HANDOFF.md line, else ask Andre]." Same for 0 "4:00pm ET 1-on-1 with Elijah": A9 says only "meeting is now at 4:00"; cite the brief or drop "ET 1-on-1 with Elijah" from the spec.
- 5a seed list (Eric's page 404, PVDS undefined, "who takes Unit of Work"): cite the brief/receipt path for each; otherwise [Unverified].
- 10 eyeballed placeholder hexes: label "NOT USED; replaced by sampled values before any page is built."
- 3 10x-Team reasons: see D10.

## Fixes applied (main session)
All 9 non-COVERED items, the 1 contradiction, D3–D12 and the 6 gap-fill sentences were applied to make PROMPT.md v8. The 10x-Team reasons are now quoted from its SKILL.md, which Opus read at 13:40, so they are no longer [NV]. The meeting, Aug 1 window and Oct 15–22 dates are now cited. v8 has not been re-audited.
