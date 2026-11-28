# Receipt: intuitive-design review of the home-screen spec and canvas v4

Date: 2026-11-02. Reviewer: a separate Sonnet helper (not the spec's author). Read-only except this file. No git, no `sq-private/`, no accessibility checks, no real data.

## What was checked, and against what

- Checks applied: the 18 principles in `workspace/research/intuitive-design.md` (section 2, lines 19 to 36). Intuitive design only; interaction design is not reviewed here.
- Spec: `docs/specs/2026-10-31-home-screen-proof/spec.md`. Opened in full: lines 1 to 186 and 435 to 966 (Words, Objective, Decisions, Scope, all Acceptance A1 to A413, common-sense picks, Verification record).
- Canvas: `.../scratchpad/design-canvas/project/Main.dc.html` (version 4), all 269 lines (markup and logic).
- Not opened: spec lines 187 to 434 (Clarifications and Open Questions) and the build plan `workspace/scratch/home-build-plan-2026-10-31.md`. Every B-number below is taken from how the spec quotes it. [Unverified] against the plan itself.
- Not done: the painting images (the canvas loads them as hosted blobs) were not rendered, so nothing about contrast, squint test or looks was seen. Nothing was run in a browser.

How to read the status column:
- PASS = the spec (A-number) or canvas (line) meets the check.
- CONCERN = a gap in the spec or canvas that no decision of Jackson's settles. An option follows. Nothing was changed.
- NOT TESTABLE YET = needs the build, the paintings, or a person trying it.
- "His choice" = the spec answers the check with his own decision (B-code or his quoted words). It is reported, not counted as a defect.

## Knowledge gap (check 1): what the screen asks of Jackson to know

Measured against Jackson as the one person who specified it. The gap is small now for what he named himself and grows for anything he must remember later or explain to someone else. "Plain answer on screen?" means a line or tooltip at the spot where the thing appears.

| Thing the screen asks him to know | What he must know to use it | Plain answer on screen? | Gap |
|---|---|---|---|
| Six widget names: Advisory, Primacy, Focals, Flux, KITT, Itinerary (A93; spec line 34) | Which question each one answers | No. The plain meanings (morning brief, priorities, flags, what changed, team lanes, coming up) live only in `docs/reference/SPEC.md:178`. Canvas widgets say only "placeholder widget, not built yet" (Main.dc.html:208-210) | Small for him today; no help if he forgets. His own note: the titles "need better titling" (spec line 124, S161) |
| Advisory headings Interim, Today, Upcoming (A73 to A75) | Interim = since his last look, what changed and what was decided (`docs/reference/SPEC.md:165`); Today = what is happening today; Upcoming = next day and onward (B439) | No. Today and Upcoming read plainly. "Interim" does not, and its meaning is written in no Acceptance line | Small to medium. He renamed it himself (B84) |
| Dashboard toggle (A104 to A108) | Grid icon shows and hides all widgets | Hover name, "Hide dashboard" or "Show dashboard" (Main.dc.html:54; A412) | Small |
| Arrange mode (A127 to A130) | It is a mode: turn on, drag, turn off | Canvas draws a dashed gold edge on every widget and a note (Main.dc.html:224, 80). No Acceptance line asks for that cue | Small, but the cue is not in the spec |
| Page menu (A161 to A291) | Centre button opens it; each ring is a page; the dot on the long hand is the current page, on the short hand the previous page; dots drift; names dim until pointed at | Only hover names on points (A202). Nothing says what the hands and dots mean | Zero for him (he designed it: S124); large for anyone else |
| Cycle arrows next to the centre button (A285, A286) | They step through the six pages | Canvas arrows have an `aria-label` but no visible hover name (Main.dc.html:104-110, 109-110). A412 lists six header buttons, not these | Small to medium |
| Zen mode (A317 to A342) | Hides the interface; leave with Esc or the faint button | None specified. Canvas leaves Zen on any click anywhere (Main.dc.html:28), which A341 and A342 do not say | Small. He knows VS Code's Zen mode (S99) |
| Day/night button (A53) | Icon shows the mode now, not what a click will do | Hover name names the action ("Switch to night", Main.dc.html:59) | Small |
| Refresh (A82 to A88) | Pretend only in this proof | Shows refreshing, done, failed with stand-in times (Main.dc.html:231) | Small now. See carry-forward note below |
| Greeting in a random language (A63 to A65) | How to say it | Yes: pronunciation caption under the greeting (Main.dc.html:40; A64) | Zero |
| Faint haze on "the item that needs him" (A123) | A faint glow means it needs him | No label (D55 says only that item gets the haze) | Small |
| Gold (A365, A366) | Bright gold marks three things: the item that needs him, the main button, the selected item | No. One colour carries three meanings | Medium; see check 12 |

## The 18 checks

| # | Check | Status | Evidence and note | Option for Jackson (only if CONCERN) |
|---|---|---|---|---|
| 1 | Measure the knowledge gap | CONCERN | Table above. Two items have no plain answer on screen: the six widget names and "Interim". Gap is small for him today. The proof tests only the interface (B435), so what he knows about his real Slack and meetings is out of this review | Option A: write one plain phrase per widget and one for Interim, shown as the hover name or a small line under the name. Option B: accept the gap; add the six names to the list of "learn once" things in check 18 |
| 2 | Match his picture of the system | NOT TESTABLE YET | Needs a first-time viewer to say what they expect in each widget and heading. One thing to watch, from the spec only [Inference]: the Advisory sorts by time (Interim, Today, Upcoming; A73 to A75) while the widgets sort by topic. Interim overlaps Flux (what changed) and Upcoming overlaps Itinerary (coming up), by his design: the Advisory is "a summary of the widgets" (S165) | none yet; ask the expectation question in the walk-through |
| 3 | Follow conventions he knows | PASS | Search pill top centre (A40, A43), settings top right (A49), brand name top left (A39), grid, fullscreen-style and sun icons with hover names (A412), arrows as ‹ › (Main.dc.html:104-110). The page menu (rings, hands, astrolabe) is a deliberate departure with a stated reason: the quality bar "bold, one-of-a-kind look" (A391). His choice: the Squire name changes nothing visible (A54, B211) | none |
| 4 | Use his words, not yours | CONCERN | Plain: Refresh, Search, Settings, Hide dashboard, Arrange widgets, Zen mode (Main.dc.html:54-60, 75). Not plain: Primacy, Focals, Flux, KITT, Interim, and Advisory used as a widget and as a ring. He chose these names (S178, B84), and he also wrote that the titles "need better titling" (S161). No decision picks the better titles | Option: ask whether to keep the names and add a plain hover line (the old names are in `docs/reference/SPEC.md:178`), or to retitle |
| 5 | Clickable things look clickable | CONCERN | Header buttons look pressable (44 px circles with a border, pointer cursor, Main.dc.html:57-60) and show a gold tint when on (dashboard, arrange; :232). The widgets do not: the click target is an invisible link laid over a glass box (:68), with no hover style anywhere in the canvas stylesheet (:14-22) and no arrow or chevron. A first viewer cannot tell a widget opens something. Page points are 10 to 16 px gold dots (:185) that can read as decoration. Two-question test ("What can I do here?", "What just happened?"): NOT TESTABLE YET | Option: give widgets a hover state (brighter edge) and/or a small open mark; spec has A412 for icon buttons only. Decide whether the hover name list in A412 also covers the cycle arrows and the centre button |
| 6 | Recognize, do not remember | CONCERN | Widget names are on screen (good). Page names sit at 25% (A203; canvas 55%, Main.dc.html:190) until pointed at: his choice (S142, B279, B280). Not settled by a decision: with the menu collapsed the screen never shows which page is current. The collapsed menu holds the button, time and arrows only (A180, B372); the cycle arrows name the new page in a 2.2-second toast (Main.dc.html:233, 162) and then it is gone | Option: show the current page's name as a hover name on the centre button (needs no space on screen) |
| 7 | Show less, reveal more | CONCERN | Good: menu starts collapsed (A182), settings behind one button, widget detail behind a click. Count of controls with the menu open on the canvas: 22 (search, 5 header buttons, 6 widget links, Refresh, 6 page points, 2 arrows, centre button). With the notifications button (A92) that is 23. Rarely used controls sit in the always-visible row: arrange (A127, mine, not his) and notifications (A92, mine). His words: "minimal and not overwhelming" (spec line 123) | Option: move arrange into settings, or show it only while hovering the dashboard. Decide before the build; both were the spec author's picks, not his |
| 8 | Main thing loudest | NOT TESTABLE YET | Needs the paintings (squint test). From the markup only [Inference]: the loudest type is the greeting at 56 px (Main.dc.html:39) over widget names at 18 px; Primacy is the largest box (2/3 of the top row, :208) but holds one 13 px placeholder line. Which widget leads is his call (D48, B233); greeting size is judged by eye (A59) | none; do the squint test at the checkpoint |
| 9 | Say what just happened (data freshness part) | PASS | Spec: every widget shows a stand-in age (A121) and dims at a workday or more (A122); Refresh shows state and stand-in times (A85 to A88); a failed refresh is said first (A79, A80). Canvas shows refresh text only (Main.dc.html:231); no widget age is drawn yet. Feedback part is kept in interaction design | none |
| 10 | Do not hide the main way around | PASS (his decision B187) | Pages are reached from the page menu only, plus a widget click (B187, B396). Menu is collapsed at start (A182), so the six pages are behind the corner button. Reported as his choice, not a defect | none |
| 11 | Labels predict what is behind them | NOT TESTABLE YET | Every click in this proof ends in "<name>: not built yet" (A125; Main.dc.html:191, 225), so there is nothing behind a label to compare with. Test it when pages exist | none |
| 12 | One meaning for one thing | CONCERN | (a) Two sun icons, two jobs: the day/night button (Main.dc.html:59) and the centre button that opens the page menu (:115) are both a circle with eight rays. A53 and A185 make both show the sun by day; canvas shows the sun at night too. (b) Bright gold means three things: needs him, main button, selected item (A365); the canvas also uses gold for ring lines, the greeting caption, the toast edge and the ripple. (c) PASS: same names for widgets and rings; one "not built yet" wording; warning colour only for problems (A369) | Option (a): keep the sun on the day/night button and give the centre button a different mark (art is a stand-in anyway, B242). Option (b): list the three gold jobs in the walk-through and ask what gold means |
| 13 | Teach in place, quietly | CONCERN | Done well: pronunciation caption (A64), "Search Squire (not built yet)" placeholder (Main.dc.html:36), stand-in labels (A384), arrange-mode note in canvas (:80). Missing: nothing explains the hands and dots on the page menu, and nothing says Esc leaves Zen (A341) | Option: one line of hover text on the centre button ("page you are on: long hand"), and a short "Esc to leave" shown briefly on entering Zen. Or accept both as learn-once in check 18 |
| 14 | Prevent wrong guesses | NOT TESTABLE YET | Needs Jackson's own answer to "what do you expect this to do?" for Zen, dashboard toggle, arrange, reset layout (A137), Squire name. Risks seen on paper [Inference]: the day/night icon shows the mode now while the click goes to the other mode (his choice, A53, B209); the Squire name looks like Home but does nothing visible (his choice, B211) | none yet |
| 15 | Lower the effort | PASS | Advisory headings: 0 clicks (visible on open, Main.dc.html:208). Page menu: 1 click (A177). A widget's page: 1 click, then "not built yet" (A125). Settings, Zen, day/night, dashboard: 1 click each. Cycling to any page: at most 5 arrow presses. Timing on real questions waits for the real build (B435) | none |
| 16 | Test with people who did not build it | NOT TESTABLE YET | Planned: the Verification record has a walk-through by someone who did not build it (spec Verification record, 3rd to last bullet). It does not say how many people or whether Jackson counts. He specified the screen, so his hesitations measure the author's gap [Inference]. NN/g advice is up to about 5 users (research check 16) | Option: ask how many walk-through people (1 to 5) and whether Jackson is one; list the tasks first (check 18) |
| 17 | Do not take good looks for proof | CONCERN | Looks are judged by eye only: A391, A401, A404, A409 to A411. The walk-through exists to balance that, but the spec has no plain-version comparison, which the check asks for | Option: run the same walk-through once on a plain background and once on the painting, and compare hesitations |
| 18 | Decide where zero gap is worth the cost | CONCERN | The spec has no list of tasks that must need no learning versus tasks he may learn once. The walk-through says "the main tasks" without naming them (Verification record) | Option: Jackson writes the list. Tasks the spec supports, as raw material: see the open Advisory; hide the dashboard; switch day/night; enter and leave Zen; open the page menu; go to a page; move a widget; change a setting; refresh |

Count: PASS 4 (checks 3, 9, 10, 15). CONCERN 9 (checks 1, 4, 5, 6, 7, 12, 13, 17, 18). NOT TESTABLE YET 5 (checks 2, 8, 11, 14, 16). Total 18.

## Things Jackson decided that this review reports and does not call defects

- Primacy largest (A113, D48, B233), Advisory a small widget in the top row (A70, B95).
- Page names dimmed until pointed at (A202, A203; S142, B279, B280).
- Pages reachable from the page menu only, plus widget click (B187, B396).
- Squire name changes nothing visible (A54, B211).
- Day/night icon shows the mode now (A53, B209).
- Greeting in a random language each open, with a caption (A63 to A65; B384, B385).
- Renamed Advisory headings and widget names (B84, S178, B228, B439), with his own note that titles need work (S161).
- Two golds (B347), gold as the only accent (B432).
- Collapsed menu shows button, time and arrows only (B372).

## Canvas v4 against the spec (not intuitive-design findings; noticed while reading)

- Menu starts open (Main.dc.html:151, `menu: true`); A182 says collapsed. This matters for check 7.
- No notifications button (A92, A412 lists six header buttons; the canvas has five).
- Settings opens only a "Not built yet" toast (Main.dc.html:60); A292 says the settings show.
- Day/night and centre buttons never show a moon (Main.dc.html:59, 115); A53 and A186 say sun by day, moon by night.
- Zen: any click leaves it (Main.dc.html:28); Zen button is full white, not about 35% (A340); A341 and A342 say Esc or the button.
- Whole widget is one link; A77 and A78 describe clicks on lines inside the Advisory.
- No widget age or haze item drawn (A121, A123); widgets hold one placeholder line, not a few made-up rows (A120).
- Greeting caption is gold text (Main.dc.html:40) against A364 and A367; several labels are 11 or 12 px (Main.dc.html:80, 116, 190, 196) against A374.

## Carry-forward note (not for this proof)

Refresh is pretend here. In the real build it costs money (`AGENTS.md`, Before you start). Check 14 will then need his answer to "what do you expect pressing Refresh to do?", and the button should say that it costs. This belongs in the later spec, not this one.

## Limits of this receipt

- Review of paper and markup only. No image seen, nothing run. Status of checks 2, 8, 11, 14 and 16 stays open until the build and a person try it.
- Spec lines 187 to 434 and the build plan were not opened; B-code quotes are as the spec gives them.
- The 18 checks are themselves marked UNCHECKED in `intuitive-design.md` for their last edits (research file line 3), so this review rests on a file that is not fully checked.
- This receipt is itself unchecked until another reviewer reads it.

## Questions for you

1. The six widget names and "Interim" have no plain meaning on screen. Keep as is, or add a plain hover line? Options: keep / hover line. Suggested default: hover line.
2. Should widgets get a hover state and an open mark so they look clickable? Options: yes / no. Suggested default: yes.
3. Should the centre button and the cycle arrows get hover names like the other header buttons? Options: yes / no. Suggested default: yes.
4. Should hover on the centre button also name the current page while the menu is collapsed? Options: yes / no. Suggested default: yes.
5. Arrange (A127) and the notifications button (A92) were the spec author's picks. Keep them always visible, or put arrange in settings? Options: keep / move arrange. Suggested default: move arrange.
6. The day/night button and the centre button both show a sun. Give the centre button a different mark? Options: yes / no. Suggested default: yes.
7. Add one-line teaching for the page menu hands and for leaving Zen? Options: yes / no / accept as learn-once. Suggested default: accept as learn-once, and list them in the check-18 list.
8. Will you write the list of tasks that must need no learning (check 18), and say how many people do the walk-through (check 16)? Options: yes / later. Suggested default: yes, before the build.
9. Add a plain-background run of the walk-through to compare with the painted one (check 17)? Options: yes / no. Suggested default: yes.
