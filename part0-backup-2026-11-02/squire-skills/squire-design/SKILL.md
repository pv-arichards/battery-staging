---
name: squire-design
description: Design system and review rubric for Andre's minimal, not-overwhelming local KITT dashboard (Needs you strip, team topics with new-since-last-visit markers, collapsed what-changed feed, reference tabs for people, glossary, decisions, risks, documents and meeting prep with questions to ask). Use this skill whenever anyone builds, restyles, edits, or reviews any page, component, copy, color, layout, or empty and error state of that dashboard, even for a small tweak, and whenever the user says dashboard design, minimal, not overwhelming, PVDS style, design tokens, or review the page. Every page change must be scored against references/checklist.md before it is called done.
---

# KITT dashboard design

This skill is the design system and the review rubric for one page: Andre's local morning dashboard. The page is read once a day, alone, to answer "what needs me and what moved". Requirements R5 (minimal and not overwhelming) and R6 (design rests on sourced knowledge, not training alone) in `REQUIREMENTS.md` govern everything here.

## Authority: what this skill rests on

Every rule below cites one of these sources, or is tagged [opinion]. Do not add a rule from memory of "good UX". If a new situation has no rule here, research it from a primary source, or propose it as [opinion] and ask Andre.

| Tag | Source |
|-----|--------|
| PVDS | Planview Design System docs, https://design.planview.com, cited by doc path |
| NNg | Nielsen Norman Group articles, cited by URL in `references/checklist.md` |
| WCAG | W3C WCAG 2.2 Understanding pages |
| LOCAL | locally installed skills, secondary only |
| Brief | Andre's own requirements, `REQUIREMENTS.md` and the request that created this skill |
| [opinion] | no authoritative source. Listed under "Needs Andre's approval". Never silently promote to fact. |

Known gaps (no authoritative source found): PVDS publishes no hex values (so `references/tokens.css` uses placeholders), has no dashboard page, and says nothing on density modes, reduced motion, or "new since last visit" markers. Material 3 and Apple HIG could not be fetched, so nothing here cites them.

The dashboard is not a Planview product. "PVDS-flavored" is a design choice [opinion]. The PVDS principle behind it is that consistency lets users "rely on recognition rather than memorization" (PVDS `/overview/overview/principles`).

## When to use

- Building or changing any part of the dashboard: layout, a section, a component, copy, a color, a state.
- Reviewing the page or a diff to it.
- Writing the data shape that feeds a section, because the display rules below limit what the data may contain.

Not for: refresh scheduling, source ranking, or summarization logic. Those belong to the other dashboard skills.

## Layout spec

One column, reading order top to bottom. No side panels at first. Order follows importance: act, orient, verify, look up [opinion]. Content width about 720px [opinion]. Reading text stays at 50 to 75 characters per line (NNg chunking, https://www.nngroup.com/articles/chunking/; WCAG 1.4.8 caps at 80). Measure in real characters, not `ch` (see checklist item 8).

```
Header          title (H1), "Last visit: Oct 21, 2026", Refresh button, per-source freshness chips
Needs you       at most 5 rows, "Show N more" for the rest
Topics          Section group, one Section per topic
What changed    one Section, collapsed
Reference       tab group: People | Glossary | Decisions | Risks and questions | Documents | Meeting prep
```

The first screen at 1280 by 800 holds the header, Needs you, and topic headers, nothing else [opinion; see checklist item 2]. Reference material stays below it.

### Header
- One H1. The last visit date and a Refresh button. Freshness chips for each source (see interaction rules).
- Source for chips and last visit: Brief ("per-source freshness chips"). Refresh button: Brief (REQUIREMENTS "manual Refresh button").

### Needs you
- Title style "Needs you". Rows are PVDS list items: one line title, one Small line in Text secondary, one source chip.
- Only items with a named action for Andre qualify [opinion, from NNg heuristic 8: https://www.nngroup.com/articles/ten-usability-heuristics/ "irrelevant or rarely needed"].
- Cap of 5 visible rows [opinion, NNg chunking range 3 to 6]. More sit behind one "Show N more" control. If more than 5 exist, show a primary Counter next to the title (PVDS `/components/data-display/counter`). Use the critical (red) Counter only for overdue items [opinion].
- One primary action per row. A source chip link is that action here. Do not hide it in a menu (PVDS `/components/widgets/widget`).
- Zero items: show exactly "Nothing needs you today." as a single List info style line, Text secondary. No illustration, no button (PVDS `/components/feedback/empty-state`: "Be direct", label required, button optional). The phrase is Brief ("Nothing needs you" empty state).

### Topics
- PVDS Section group (`/components/section/section-group`): each topic is a Section with a Title header, a Small sub label in Text secondary that holds the one-line current state, and a chevron disclosure. Dividers between sections. Several may be open at once.
- Collapsed topic headers must describe their content, so the state line is always visible (NNg accordions, https://www.nngroup.com/articles/accordions-on-desktop/).
- New-since-last-visit marker: a primary Counter next to the topic title plus the words "N new since Oct 21, 2026", and a "New" badge on each new item. Never color alone (WCAG 1.4.1). Never red. No source covers this marker (gap 7), so treat it as [opinion] and test it with Andre.
- Default state: collapsed, except topics with new items [opinion]. See open decision O5.
- Inside a topic: at most 5 latest items, then one centered footer link such as "View all in chat" (PVDS widget footer pattern, `/components/widgets/widget`).
- An item is a second disclosure level: title and one meta line visible, the summary and extra sources on expand.

### What changed
- One Section, collapsed by default. Header: "What changed since Oct 21, 2026" with a sub label giving counts.
- Rows grouped by day, newest first, each with a source chip. About 20 rows, then "Show older" [opinion]. This is the second disclosure level.
- This is the catch-all, so it may be denser than the top of the page. It stays collapsed so the first view stays quiet (NNg accordions).

### Reference tabs
- PVDS horizontal tab group (`/components/navigation/horizontal-tab-group`): small size (36px), 2px primary500 underline. Tabs navigate and never run actions. Seven or more tabs overflow into a more menu in PVDS. This skill wraps the tabs onto a second line instead, because a more menu hides tabs [opinion].
- People: Avatar small plus name, role as sublabel. Glossary: term, one-line definition. Decisions: title, date, one-line outcome, source. Risks and questions: three groups (Risks, Open questions, Dependency watch-list), one badge per row with the PVDS Risk label (None, Low, Medium, Medium-high, High) as text. Documents: title, source, date.
- Each list shows a filter input and at most about 5 rows before "Show more" [opinion].
- Meeting prep: the next meeting first, the rest behind a "Later this week" Section [opinion].

### Questions you could ask (inside Meeting prep)
- At most 3 per meeting, each one sentence, front-loaded with the topic ("Design system: do we have a plan to ...?"), each with a "Why now" line and a source chip. The cap of 3 is [opinion].
- Label the list as suggestions. Name the meeting it fits. Nothing forced: show "No questions for this meeting yet." instead of filler (Brief: "Nothing forced").
- Keep it off the first screen. If a meeting is today, a single "Ask today" row in Topics is allowed [opinion].
- A question should add a perspective others are not raising, and cite the specific item that prompts it. This rule has no design source (gap 8). It comes from the Brief.

## Content rules (PVDS voice)

Source: PVDS `/content/writing-guidelines/*`. `scripts/check_copy.py` enforces the mechanical ones.

- Sentence case everywhere. Exceptions: proper nouns, product names, acronyms. Section Title style is uppercase by CSS only (PVDS Title style), never typed in capitals.
- Active voice. Address Andre as "you". Simple tenses ("View was saved", not "has been saved").
- No em dashes. Simplify the wording. Avoid semicolons, ampersands, slashes. Use the serial comma. Periods only on full sentences. Short bullet phrases take no capital and no period.
- No exclamation points. Never write "successfully".
- Dates are "Jan 1, 2024" everywhere in the UI. No ordinals ("1st"). Ranges use a spaced en dash: "Jun 15, 2024 – Jun 30, 2024". Numeric YYYY-MM-DD appears only in a date picker.
- Times: "7:00 AM". PVDS date conventions, as read for this skill, give no time format. This is [opinion].
- Terms: email, sign in, information, select, search, show, edit, details panel, work item (PVDS `/content/writing-guidelines/terminology`).
- Errors say what happened, the cause, and how to fix it (PVDS `/content/writing-guidelines/user-feedback`).
- Front-load: start headings, rows and sentences with the information-carrying words (NNg F-pattern). One idea per paragraph. List labels are short, verb first when they are actions, with no articles (PVDS `/components/list/list-item`).
- Never show a claim without a source (REQUIREMENTS R3). Never invent a summary.

## Interaction rules

1. **Two disclosure levels at most.** Reveal controls go: block, then item. Never a third level (NNg progressive disclosure, https://www.nngroup.com/articles/progressive-disclosure/). Avoid two paths to the same hidden content.
2. **Disclosure uses the PVDS Section pattern.** Chevron button, 150 ms ease-in-out expand, collapsed content leaves the tab order, label says what is inside (PVDS `/components/section/section`, `/components/actions/button-disclosure`, `/foundation/utilities/motion`).
3. **Source chips have descriptive labels.** A chip reads "Kind, where, date" such as "Chat thread, #team-example, Oct 21, 2026", never "source" or "link". The chip is a link and opens the source. The label tells people what they will find (information scent, NNg progressive disclosure). Chips wrap instead of truncating, so no hidden text. The PVDS 180px chip maximum is waived for this reason [opinion].
4. **Stated versus inferred.** Every claim says in text whether Andre can read it in the source or the page derived it: "Priya Nair said this" or "Inferred from two unanswered questions". Inferred items say what they were inferred from. Use plain text on the meta line, not a second badge, so the one-badge rule holds. Basis: Brief and REQUIREMENTS R3. The exact wording is [opinion].
5. **Per-source freshness chips** in the header: "Chat channels, updated Oct 22, 2026, 7:00 AM". A stale source reads "stale. Last updated ...". A failed source reads "refresh failed. Last updated ...". State is carried by the words, with color as reinforcement only (WCAG 1.4.1). Basis: Brief and PVDS widget "Include different states".
6. **Failed refresh.** Keep showing the last good data. Add one block above Needs you in Text error with three lines: what happened, the cause, the fix, plus a Refresh button (PVDS `/components/feedback/empty-state` Error type, `/content/writing-guidelines/user-feedback`). If nothing can be shown, use the PVDS default: "Oops... something went wrong. Information could not be loaded." with a Refresh button. Hide the header Refresh button while the error block shows, so there is one path.
7. **Empty state for Needs you** is "Nothing needs you today." (see layout).
8. **Every block has loading, empty and error states.** Loading is a skeleton, with no animation beyond what PVDS allows (PVDS widget).
9. **No toasts, banners, auto-refreshing counters, or sounds.** PVDS Message center is for feedback after a user action, not system notifications (PVDS `/components/feedback/message-center`).
10. **Links navigate, buttons act.** A row click opens details, a link leaves the page (PVDS widget "Navigation vs Detail panel", message-center).
11. **Keyboard.** Every control is reachable by Tab, Enter and Space toggle disclosures, arrow keys move between tabs. Focus ring is 2px, inside, in the Focus border color, shown on keyboard focus only (PVDS `/foundation/utilities/states`; WCAG 2.4.7). Targets are at least 24px (WCAG 2.5.8; PVDS small-compact is 26px).
12. **Motion.** Only expand, collapse, chevron rotate (150 ms), fade (300 ms). Disable all under `prefers-reduced-motion` (WCAG 2.3.3 technique C39; PVDS has no rule). No entrance animation [opinion].
13. **Remembering state.** Remembering open and closed sections between visits is allowed [opinion] and not built in the prototype.

## Visual system

Use `references/tokens.css`. It defines PVDS token names as CSS custom properties. Rules:

- Use semantic tokens (text, background, border). Use raw palette tokens (`gray-*`) only for badge, tag, chip and avatar fills, where PVDS names them (PVDS `/foundation/colors/color-system`, "Choosing colors").
- Surfaces: page `background-neutral-50`, sections `background-neutral-0`. Lighter sits higher (PVDS). Use a border or the Small shadow to separate lookalike surfaces. Only section containers get the Small shadow [opinion].
- One accent: `primary-500`. Status colors only for status, always with a text label.
- Type uses the PVDS styles: H1 18/30, Title 12/14 uppercase with 1px tracking, Regular 13/16, Small 11/13. Semibold sparingly. Proxima Nova is the PVDS typeface. It is licensed, so the stack falls back to system fonts. Say so to Andre whenever he sees the page.
- Spacing comes from the PVDS scale only: 5, 10, 20, 36, 46px. Between groups 20 or 36, inside groups 5 or 10 [opinion on which steps].
- Radius small (2px) on containers, rounded on badges, counters, chips.
- Body text size is not decided. See O1.
- Dark theme is optional and [opinion]. See O3.
- Every color pair in `check_contrast.py` must pass. When you add a color pair, add it to `PAIRS` in the script in the same change.

The hex values are placeholders. They pass WCAG but do not match Planview's real palette. When Andre can read the PVDS Figma file or the `@planview/pv-uikit` package, replace the values and rerun the script.

## Required review step

Before reporting any page change as done:

1. Run `python3 -I scripts/check_contrast.py` (must exit 0).
2. Run `python3 -I scripts/check_copy.py` on the changed data files and on text extracted from the page (must exit 0).
3. Run `python3 -I -m unittest discover -s scripts` (must pass).
4. Open the page at 1280 by 800, at 320 wide, and by keyboard only. Open every state view.
5. Score all 23 items in `references/checklist.md`. Write a table: item, pass or fail, evidence you measured. Do not mark a pass from memory of the design.
6. Any fail on a blocker (items 1, 2, 3, 11, 12, 13) blocks release. Report every fail to Andre by name. Do not soften a fail into a note, and do not quietly change a rule to make a fail pass. If a rule seems wrong, say so and put it under "Needs Andre's approval".

## Needs Andre's approval

Everything below is [opinion] or an unresolved conflict. Do not treat it as decided.

Open decisions (do not decide for Andre):
- **O1. Body text size.** PVDS Regular is 13px (PVDS `/foundation/utilities/text`). Research suggested 15 to 16px with line height 1.5 for a reading page (LOCAL design-critique, body at least 16px). The prototype shows both: `?body=13` and `?body=16`. The token is `--kitt-body-size`.
- **O2. Exact caps.** Needs you 5, questions per meeting 3, feed rows 20, rows per reference tab 5, content width about 720px. No source gives these numbers. NNg gives only a range of about 3 to 6 for chunks and warns against arbitrary caps. Treat as tunable defaults and try them for a week.
- **O3. Dark mode.** PVDS has a dark theme but publishes no values. The dark block in `tokens.css` is placeholder and [opinion]. Delete both dark blocks to remove it.
- **O4. Type size count.** NNg says at most 3 type sizes. The PVDS scale puts four in use here (18, 12, 13, 11). Following PVDS fails checklist item 7. Andre decides which source wins.
- **O5. Open topics versus the quiet first screen.** Checklist item 4 opens topics that have new items. Item 2 wants only headers on the first screen. When a topic is open near the fold, items show. Andre decides: collapse all by default, or accept open topics.

Other [opinion] choices (approve or change):
- One column, section order, 720px width, tab wrapping instead of a more menu, Needs you qualification rule, "New" marker design, section Small shadow, chip max width waiver, time format "7:00 AM", wording of the stated and inferred labels, spacing step choices, remembering open state, the "Ask today" row, the meeting-question quality rule, PVDS-flavored look for a non-Planview page, and all placeholder hex values.

## Files

- `references/tokens.css`: PVDS token names as CSS custom properties. Light required, dark optional and [opinion].
- `references/checklist.md`: the 23 item pass or fail rubric with sources and tests.
- `scripts/check_contrast.py`: WCAG contrast ratios for token pairs. `scripts/check_copy.py`: PVDS voice checks. `scripts/sync_prototype.py`: copies tokens and data into the prototype. `scripts/test_check_contrast.py`: tests for all three.
- `prototype/index.html` and `prototype/sample-data.json`: static prototype, fake data, single file. Serve with `python3 -m http.server` from `prototype/` and open `index.html`. Add `?state=empty`, `?state=error`, `?state=nodata`, `?state=loading`, `?body=16`.
