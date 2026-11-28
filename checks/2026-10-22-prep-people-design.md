# Design gate: people.html
Auditor: 12c-sonnet-audit-design-people. Date 2026-10-22. No accessibility checks (A14).

## VERDICT: DO-NOT-SHIP (1 high fix, then SHIP; the rest are medium/low)

TL;DR: layout, palette, interactions, overflow and console are clean. Two visible defects block: the page's own nav tab says "People COMING", and footnote numbers jump (1, 2, 16, 17, 16, 18, 30...).

## What I ran
Playwright (06e node_modules) on file://W/site/people.html at 1280px and 375px. Screens in W/docs/reviews/people/screens/ (d1280-*, m375-*). Scripts: agents/12c-sonnet-audit-design-people/qa.js, h.js, e.js. Skills read: frontend-design, design-critique, interaction-design, browser-qa; also docs/decisions/design/_index.md and refs/rules.md.

## Passes
- Console: 0 errors/warnings/failed requests at both widths.
- Sideways overflow: none (scrollWidth = clientWidth at 1280 and 375; no element past the right edge). The top nav scrolls sideways inside itself on 375 (by design).
- Layout type: Card/Block as decided (design/_index.md). 30 cards in an auto-fill grid; 3 across at 1280, 1 across at 375.
- Palette only: every computed colour is one of the palette.css hexes (ink, cream, vermilion, cocoa, jade, teal, sand, surface #fbf9f1 from tokens). Small text uses ink or cocoa (5.65:1) only; vermilion/teal used for borders only. Header kicker is sand on ink.
- Interactions all work: card click opens/closes (aria-expanded, + turns into x, card spans full width, orange border); Enter key opens; 5 topic chips filter (counts 13/9/8/12/10 of 30; status line updates; pressed state flips); opening a card under a filter shows that topic's facts only; footnote popups open on click at both widths, stay inside the viewport (1280: 270-943; 375: 27-367), link to references.html#ref-<ID>, Escape closes.
- Hover/press/focus/transition rules (refs/rules.md 01, 02, 04): chips and cards have hover, :active scale, 120-200ms transitions; reduced-motion handled by tokens.css.
- Hands-on element: yes (chips + expand).
- Empty filtered sections: none; each filter leaves cards in both sections.
- Generator: runs fail-closed on missing curated fact ids; no crash. See G1-G3 for bugs.

## Fixes, severity-ranked
HIGH
1. Nav shows "People COMING" (greyed, not a link, no current-page mark) on the People page itself. Cause: site/assets/nav-built.js lacks people.html (known; builder's output.md). Fix: add people.html to nav-built.js (or rebuild it). Same applies to Glossary/Canopy once built.
MEDIUM
2. Footnote numbers jump on screen: first card shows [1] [2], second [16] [17] [16] [18], third [30] [31]... Cause: fn() numbers facts in generator-call order, and each collapsed card body (hidden) consumes numbers before the next card's visible notes. A reader sees gaps and a repeat. Fix (G1): number in visible-DOM order (cards' top-level notes first), or use fact IDs as labels, or number lazily per card on first open.
3. Deep link under sticky bar: opening people.html#p-josh-bush scrolls the card so its name and role are hidden behind the filter bar (screens/d1280-hash.png). html{scroll-padding-top} is nav+16 = 68px but nav + bar is 113px (1280) or 189px (375). Fix: set scroll-padding-top on this page to calc(var(--nav-h) + 80px) at desktop and larger at mobile, or scroll the card with an offset in JS.
4. On 375 the sticky chip bar takes 137px plus the 52px nav = 189px of 812 (23% of the screen) while reading cards. Fix: make the bar non-sticky below 700px, or put chips on one horizontally-scrolling line.
LOW
5. Ideas per screen: the first 1280 screen shows heading, TL;DR, 6 chips and 3 cards each with 4 lines (role, ask, spoke-in note, tags), about 12 items, over the 4-idea limit. Fix: show name + role + tags on the closed card; move "Spoke in..." (identical sentence on all 10 KITT cards) into the section intro or the open card, it also repeats 10 times.
6. Tap targets: card headers are 28px tall (chevron 28px), footnote links ~12px tall on mobile; chips 36px. Fix: padding on .phead to 44px; not an a11y finding, a thumb-reach one.
7. Tag pills and chips look alike (both ink-outlined pills; chips are buttons, tags are not clickable). Fix: give tags a square-ish or filled-tint style so they are not mistaken for filters, or make tags clickable to filter.
8. Open card jumps to full grid width, so neighbours reflow and the clicked card moves. Fix: scroll the opened card into view after expanding, or expand in place without spanning.
9. Uppercase tracked kicker labels ("WHAT THEY HAVE SAID OR OWNED, NEWEST FIRST") are the frontend-design "all caps eyebrow" tell, but they follow tokens.css .kicker, so leave unless Opus wants it changed globally.

## Generator bugs (build_people.py)
- G1 (see 2): fn() numbers by call order, not display order.
- G2: the same fact id can be cited several times on one card (the all list and per-topic lists, e.g. [16] twice) with separate cite ids; harmless but inflates the 216 footnote links vs 160 facts.
- G3: JS deep link runs only on page load (a hash-only change inside the page does not open the card); and uses querySelector(location.hash), which throws on ids that are not valid selectors. Fix: use getElementById(location.hash.slice(1)) and a hashchange listener.
- G4: nav-built.js dependency (see 1).
- Identity merges (elijah=Elijah Manor etc.) are flagged on cards; that is a facts-gate matter, not checked here.

## Not checked (out of gate)
Quotes/claims accuracy (facts gate), wording (reader gate), accessibility (A14).
