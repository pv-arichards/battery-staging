# Implementation Plan: KITT catch-up deck v2

Status: draft for Jackson's approval. It follows the approved spec `plans/deck-v2-spec.md` (approved 2026-11-10: "Approve; fix the 13 in the plan (Recommended)"). Earlier version: `tasks/plan.md.before-revision`. Review checklist, written before this draft: `tasks/plan-review-checklist.md`.

## Overview
Rebuild the 105-slide deck (`reports/kitt-catch-up-slides-v1.html`; 105 slides counted by script ˢʳᶜ) into fewer, fuller slides that explain and connect the facts in everyday words, using the layout of pictures 3-4 and the colours of pictures 1-2. It is built one section at a time, and each section is checked before the next starts. Jackson's asks, word for word: `plans/deck-v2-plan.md`. Every rule the build follows: the approved spec.

## How far this plan goes
AGENTS.md rule "Plans pass review in three rounds at most": "Plan only up to the next decision Jackson must make". The next decision is Checkpoint A, where Jackson approves the layout spec (T1) and the content map (T2) and sees the tests fail on a broken sample page (T3). The steps after Checkpoint A stay one line each until he answers there.

## Decisions (each marked by whose it is)
- Everything in the spec's "Open questions" 1-10: Jackson's answers, written into the spec.
- Pictures 1-2 set colour only, and pictures 3-4 set layout only (Jackson: "the layout pics i didnt send for their color").
- Tests use Python Playwright (Jackson: "then use this"); tests run at 3440x1440 and 2056x1329 only (Jackson: "Only my two sizes").
- A copy is saved after each passing section, with no git (Jackson: "A copy after each section (Recommended)"; "no git right now").
- The main agent does the first reading of the pictures and every side-by-side visual check itself; a fresh Sonnet checker then gives a second, independent read, which never replaces the first (mine; the handoff `handoff/HANDOVER-2026-11-10-0532.md`, Key Decisions, says "the v1 failure came from delegating it"). This is Open question 2.
- The five gap files (`reports/sections/*-gaps.md`) count as allowed sources (mine). This is Open question 1.
- The content map is split into one task per source section, and the 47-point section into two (mine; AGENTS.md "Small pieces, never the whole thing at once").
- Helpers run at medium effort (mine; AGENTS.md requires a named effort level, not this one).

## Order of work
```
T1 layout spec ─┐
T2 content map ─┼─> Checkpoint A (Jackson) ─> T4 reference slides ─> Checkpoint B (Jackson)
T3 tests fail  ─┘        ─> T5 first section ─> Checkpoint C (Jackson) ─> T6a..T6h one section each ─> T7 whole deck
```
T2-0 (the content-map checker) comes first, then T2a-T2i (different files, may run side by side), then T2-frame and T2-total. T1 can run alongside them. T3a-T3h are all in one test file, so they run one after another; T3a-T3f need only the spec, and T3g-T3h need T2-total.

## Task list (details in `tasks/todo.md`)
- [ ] T1 Layout and colour spec
- [ ] T2-0 Content-map checker, shown failing on a broken map
- [ ] T2a-T2i Content map, one source section each (T2f in two halves)
- [ ] T2-frame The deck's own frame slides (title, roadmap, Part dividers, opening questions, "What is still unknown" cards)
- [ ] T2-total Slide count and stop rule
- [ ] T3a-T3h Tests, one job each, each shown failing on a broken sample page
- Checkpoint A: Jackson approves T1 and T2 and sees the T3 failing-test output
- [ ] T4 One reference slide per layout style (one line until Checkpoint A)
- Checkpoint B: Jackson approves the reference slides
- [ ] T5 First section: title, roadmap and "In one minute" (one line)
- Checkpoint C: Jackson sees the first section
- [ ] T6a-T6h One section each, in the source page's order (one line each)
- [ ] T7 Whole-deck check against the spec's success criteria 1-10

## Risks and Mitigations
| Risk | Impact | Mitigation |
|------|--------|------------|
| A plain retelling adds a meaning the source does not state | High | Every sentence is built from source phrases (spec Content rules); a fresh Sonnet checker (medium effort) checks every phrase per section |
| My reading of the pictures is wrong | High | T1 names the picture behind every trait; T4 screenshots are compared side by side with the pictures, and Jackson approves them at Checkpoint B |
| A helper quietly skips work | High | Every helper ends with a "Not done" list; each item is sent back or put to Jackson (handoff "How to work after the compact") |
| A section breaks something built earlier | Medium | The whole test suite runs after each section, and the copy in `reports/deck-v2/snapshots/` allows undoing to the last good section |
| Too many "Not stated in the sources" lines | Medium | The spec's stop rule: if any Part has more of these than sourced lines, the build stops and Jackson is told |

## Open Questions (each goes to Jackson in the question box, one at a time)
1. May the five gap files (`reports/sections/*-gaps.md`) be used as sources, alongside the catch-up page and the five section files? (mine; the final spec review, item N11, asked for this)
2. Does the main agent do the first reading of the pictures and every visual check, with a fresh checker as a second read? (mine)
3. What is a "Part"? The spec says the roadmap has "exactly three numbered steps" with "the sections grouped into three parts", and also "every section starts with a Part divider". Either the 9 source sections are grouped into 3 Parts (3 dividers), or each of the 9 sections is its own Part (9 dividers, with the roadmap's 3 steps grouping them). This changes the frame slides (T2-frame) and the stop rule's "any Part". (round 1 review, B7)
