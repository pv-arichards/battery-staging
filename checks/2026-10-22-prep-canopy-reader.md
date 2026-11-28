# Reader gate: canopy (brand-new hire test)

Gate: reader. Page: site/canopy.html. Reviewer: agent 19-haiku-audit-reader-4pages. Review only; no site edits.
Verdict: REVISE.

## TL;DR
The lead is a good start: zoom levels, KITT's four parts, and a note on conflicts. But two lead claims go further than the sources. The lead says "Fact Store (aka Mutation Store)" and "The Unit of Work is leaving KITT". A reader who trusts the lead gets a firmer picture than the sources give. Also, KITT is never defined. Fix those, link terms to the glossary, and remove the duplicated text.

## Measurements (method: visible text from site/canopy.html, including panels)
| Measure | Value | How |
|---|---|---|
| Words, all text, extractor A | 3,281 | extract_text.py |
| Words, all text, extractor B | 3,622 | count_default_visible.py |
| Words visible on load | 659 | count_default_visible.py |
| Words in side panels (hidden attribute or inline display:none) | 2,963 | count_default_visible.py |
| "Not in our docs; question queued" | 28 | grep |
| Footnote tags | 209 | grep |
| Links to glossary.html | 0 (verified in HTML) | grep |

[NV] Panel text may count as hidden only through attribute and inline style. Class-based hiding not checked.

## Read coverage
- Read in full: all of the extracted text, including the side panels and the Where sources disagree section.

## Terms I cannot follow
Glossary links from this page: 0 (verified in HTML). Nothing on the page links to a definition.
- KITT: the lead says "KITT's work is Policy, the Fact Store ..." and no line says what KITT is. Team KITT card: "Not in our docs; question queued (Q10)". Not linked.
- Planview: "What it is: Not in our docs; question queued (Q15)". Not linked.
- Portfolio Intelligence ("2030"), PI: Not linked.
- Slice 1, Policy, Outcome Alignment policy (POL-001), Fact Store / Mutation Store, Unit of Work, The UI: Not linked. These are the page's core nouns.
- Pvds component set, Planview blue toolbar, app shell: Not linked.
- Ensemble, PlanviewOne, dovetail mono repo, Planview.Framework, Planview.Gateway, Planview.Capabilities: Not linked.
- Ontology, Platform Ledger, Detect / Recommend, Nima, Data Fabric, GraphMetadata, Work Breakdown Structure (WBS), OLAP ("cross-tenant analytics (OLAP)"): Not linked. OLAP unexplained.
- Metaverse, HybridSolutions, AdaptiveWork, Portfolios, Polaris: Not linked.
- "Squire": named as the source of findings ("Squire found no answers..."). A new hire does not know Squire is the research tool. Not explained.
- "hands to", "needs", "linked to": relationship words in "Who depends on whom". Unexplained.
- Status badges Open, Changed, Proposed, Conflict: no legend.

## Confusing sentences
1. "KITT's work is Policy, the Fact Store (aka Mutation Store), the Unit of Work and the UI." Two problems: KITT is never defined, and "(aka Mutation Store)" is stated as fact. The glossary says the aka appears in one Slack post and is not resolved; the ADR uses only "Mutation Store". Fix: "Fact Store (called Mutation Store in one Slack post; not resolved)."
2. "The Unit of Work is leaving KITT; 7 places where sources disagree are marked Conflict and not resolved." "is leaving" is firmer than the sources. Elijah says another team is coming over to take it (FA-142). Josh says KITT lost it (FA-164). Eric does not think it blocks KITT (FA-151). Fix: "Sources say the Unit of Work is moving out of KITT. Sources disagree on details. Seven conflicts are marked and not resolved."
3. "Scope is moving: the Unit of Work left on Oct 21 and the written scope was never read." "left on Oct 21" states a move as done. "the written scope was never read" does not say who did not read it. Fix: "On Oct 21, a team said the Unit of Work was moving; the written scope has not been read by us [Opus to confirm who]."
4. "Who owns it: Not in our docs; question queued Not in our docs; question queued (Q24)" on the Nima card. Duplicated text. This is a bug. Fix: keep one phrase.
5. "No dependency is stated in our docs for this box." repeated four times. Fix: say once.
6. "Solid boxes nest inside each other. Dashed boxes are neighbors: things next to KITT that the docs name." Clear, but "the docs" is unexplained. Fix: "things next to KITT that the sources name."

## Repetition
- "Not in our docs; question queued (Qnn)" 28 times. Fix: a single legend line; keep the Q link.
- "Conflicts, side by side" section repeats the seven conflicts shown in the zoom cards. Fix: keep one place.
- "Who owns it" blocks repeat the same Q link on many cards.
- Zoom-level cards repeat the same "What it is / What it does, and what it hands on / Who depends on whom / Status / Who owns it" template for each box. Fix: show the template once, then short lines.

## Word count
3.3K to 3.6K words. 659 words visible on load. Target for the first screen: under 300 words [Judgment].

## Top 5 cuts
1. The duplicated Nima "Not in our docs" text (bug fix, one phrase).
2. The "Conflicts, side by side" section, which repeats the zoom-card conflicts.
3. "Not in our docs; question queued (Qnn)" (28). One legend line.
4. "No dependency is stated in our docs for this box." (4). One line.
5. The lead sentence "Zoom in. Start at Planview and zoom one level at a time down to the work KITT does. Click any box for what it is, what it hands on, who depends on it, its status and its owner." Shorten to one line: "Zoom in one level at a time. Click any box for details."

## Findings
- R-001 · blocker · lens: rigor. The lead says "Fact Store (aka Mutation Store)" as fact. The glossary (its naming section) says one Slack post uses "aka", and the ADR does not. Fix: attribute the aka or drop it. [Sourced: data facts show one Slack source for the aka]
- R-002 · blocker · lens: rigor. The lead says "The Unit of Work is leaving KITT". The sources are split (FA-142, FA-164, FA-151). Fix: attribute each side (confusing sentence 2).
- R-003 · blocker · lens: audience. KITT never defined. Fix: one line with a sourced description, or state in the lead that no source defines KITT.
- R-004 · weakens · lens: audience. Zero glossary links. Fix: link the core nouns (Slice 1, Policy, Fact Store, Unit of Work, Nima, Ontology, Data Fabric) to glossary cards on first use.
- R-005 · weakens · lens: brevity. 2,963 words in side panels and a duplicated conflict section. Fix: cut the duplicate section; keep the panels.
- R-006 · polish · lens: audience. Duplicated Nima text. Fix: remove one phrase.

## Verdict
REVISE. Top 3 fixes:
1. Correct the two lead claims (Fact Store aka, Unit of Work leaving KITT) so each is attributed.
2. Define KITT in one sourced line, or say on the page that no source defines it.
3. Link the core terms to the glossary, and remove the duplicated Nima text and the repeated conflict section.
