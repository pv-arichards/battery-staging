# Start Here: code + design review (06d)
Reviewed 2026-10-22. Review only; nothing in site/ was edited. Evidence: file reads plus a Playwright run (Chromium, file://, script in the session scratchpad).

## TL;DR
- **No blocker for content. 5 majors stop a clean go-live.** Pages load from file:// with zero console errors, no fetch, no modules, no XSS path.
- The footnote preview is the weak spot: tap/click closes it, keyboard cannot reach its link, and the footnote link can never navigate.
- Nav and rail link to 5 pages that do not exist yet (404).
- Focus ring is nearly invisible on the dark hero (1.87:1).
- Top lines run 101 characters wide, breaking the 70-character cap.
- References page scrolls sideways on a phone (809px at 375px).

Severity key: blocker = unusable or wrong; major = real user or rule failure; minor = polish. index.html is one line, so its findings cite the generator line in build.py.

## Verified OK
- Console errors on index, references, questions: 0. [Playwright]
- Anchors: all 14 `references.html#ref-N`, all 28 `index.html#cite-index-N`, and `questions.html#q01/q02/q04/q05` resolve. No duplicate ids. [Playwright]
- file://: no fetch, no ES modules; CSS `@import` chain and scripts load. [tokens.css L1, index.html script tags]
- XSS: footnote.js uses `textContent` for all data (L11-13); `innerHTML` in nav.js L7 and footnote.js L10 holds constants only; build.py escapes quote/label/who text (L92-97, L107).
- Reduced motion: global override at tokens.css L65 covers all transitions and animations.
- Durations 120ms / 200ms / 300ms sit in the 100-300ms rule. [tokens.css L16, start-here.css L20]
- Button states default/hover/pressed/disabled/focus all exist. [tokens.css L39-44]
- Badge rule (ink text, tint, 4px left border, word shown) is implemented as decided. [tokens.css L46-48]
- Contrast of text pairs matches decisions/design (ink 9.86, cocoa 5.65 on cream; cocoa 6.23 on surface).

## Findings

### MAJOR

**M1. Footnote tap/click closes the preview it just opened.**
- File: assets/footnote.js L23-27 and L29.
- Evidence: hover opens (pop count 1), then click gives 0. A touch tap gives 0 (mouseover opens, click toggles shut). On a phone the preview never stays open.
- Fix: replace click toggling with "click opens if closed, does nothing if open", and stop calling `preventDefault` on desktop:
  ```
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("sup.fn a");
    if(a){ if(owner!==a){ e.preventDefault(); open(a); } return; }   // 1st tap previews, 2nd follows the link
    if(pop&&!e.target.closest(".fn-pop"))close();
  });
  ```
  Then a second click or Enter follows `references.html#ref-N` (today it never navigates; only the popup's "Go to reference" does).

**M2. Footnote preview is not keyboard-reachable.**
- File: assets/footnote.js L9, L15, L29-33.
- Evidence: Tab to a marker gives no popup (no focus handler, though the header comment says "hover/focus"). Enter opens it, but the popup is appended at the end of `<body>`; the next Tab goes to the next marker (`cite-index-3`), so "Go to reference" is unreachable. `role="dialog"` with no focus move or return.
- Fix: add `document.addEventListener("focusin",...)` and `focusout` mirroring mouseover/out; or insert the popup right after the marker (`a.parentNode.insertAdjacentElement("afterend",pop)`) so Tab reaches `.go`. Drop `role="dialog"`; use `role="tooltip"` plus `aria-describedby` on the marker. Keep Esc (L28) and also return focus to `owner`.

**M3. Focus ring fails on the dark hero.**
- File: assets/tokens.css L32 and L14 (`--focus:var(--pal-jade)`). Hero background is ink (start-here.css L2).
- Evidence: jade #476956 on ink #5f2a19 = 1.87:1 (needs 3:1, WCAG 1.4.11 / 2.4.7). Computed outline on a hero footnote = rgb(71,105,86).
- Fix, append to start-here.css: `.hero :focus-visible{outline-color:var(--pal-cream)}` (topnav already does this, tokens.css L56).

**M4. Nav and rail link to 5 pages that do not exist.**
- Files: assets/nav.js L2 (all pages); build.py L74 (rail); index.html rail.
- Evidence: canopy, path-ahead, timeline, people, glossary return 404 from file:// on all 3 pages (10 dead links on Start Here, 5 per page via nav).
- Fix: before go-live, either ship stub pages (title, nav, "Not built yet") or render those nav items as `<span aria-disabled="true" class="soon">` until the page exists. Re-run the link check after the other pages land.

**M5. Top three lines run about 101 characters wide (cap is 70).**
- File: assets/start-here.css L7 (`.tldr li{max-width:none;font-size:19px}`); wrap is 1120px, so width = 1072px.
- Evidence: measured 101 ch at 19px. This is the most-read text on the page.
- Fix: delete `max-width:none` so `p,li{max-width:var(--measure)}` (tokens.css L28) applies, or set `.tldr li{max-width:68ch}`.

**M6. References page scrolls sideways on a phone.**
- File: assets/start-here.css L33 and L36; the long `file:///...` link text in each `.ref` (build.py L94).
- Evidence: scrollWidth 809 at a 375px viewport. Index and questions pass (375).
- Fix: add `.ref a{overflow-wrap:anywhere}` (or `word-break:break-all`).

### MINOR

- **m1. Marker accessible name is just "[1]".** build.py L32. Fix: add `aria-label="Reference 1"` to the anchor (and keep `data-ref`). Tap target is about 12px (tokens.css L58); inline links are exempt in WCAG 2.2, but add `padding:0 3px` to help touch.
- **m2. No skip link; 8 nav links precede content.** assets/nav.js L4-8 (WCAG 2.4.1). Fix: first child of body `<a class="skip" href="#main">Skip to content</a>`, give `<main>` an `id="main"`, style visible on focus.
- **m3. Nav exists only through JS.** nav.js L4-8; with JS off there is no nav and the body still reserves 52px (tokens.css L24). Fix: emit the nav in `page()` (build.py L37) instead of building it at runtime; keep `aria-current` set at build time.
- **m4. Unverified placeholder is shown inside quotation marks.** footnote.js L13 plus `q` styling (tokens.css L63) renders "[quote pending: ...]" as if it were a quote; references blockquote (build.py L97) does the same. Fix: render placeholders without `q`/blockquote (plain muted text) when status is [Unverified].
- **m5. Badge meaning is repurposed.** build.py L97 uses `decided` (jade) for [Sourced] and `open` (vermilion) for [Unverified]. decisions/design defines these colors for DECIDED/OPEN. Fix: add `.badge.sourced` / `.badge.unverified` in tokens.css reusing the same colors but clearly labelled, or ask Opus to confirm the reuse is intended.
- **m6. Undefined terms on the first screen.** build.py L45-47 and L51-53: Policy page, Unit of Work, Fact Store, Slice 1, PI Weekly Demo, Wendy's design appear with no gloss, about 5-6 new ideas on screen 1 (target about 4). Fix: cut the hero lines to plain statements, or link each term to the Glossary with "Not in our docs" when no source defines it. Do not invent definitions.
- **m7. Rail repeats the fixed nav.** build.py L73-75 lists the same 7 pages already in the top nav, so screen 1 shows 8 + 7 destinations. Fix: keep the rail (its one-line questions help), but drop the top-nav duplicate on this page, or shrink the rail to the next 2 pages.
- **m8. F-shape is partly met.** Top bar (hero, full width) and left stem (main column) work. The second bar ("Your opening") is as wide as the main column rather than shorter, and the right rail pulls the eye away. Fix: optional; narrow the opening card (e.g. `max-width:60ch` inside the card) so the second bar is visibly shorter than the first.
- **m9. Type scale is ad hoc.** Sizes in use: 13, 15, 16, 17.5, 19, 20, 26, 40px. 19px (start-here.css L7, L12) and 16px (L8) and 20px (L37) are not tokens. Fix: add `--fs-lead:19px` to tokens.css and use it; replace 16/20 with `--fs-small`/`--fs-h3`. Badge/qn at 13px is below the 15px "small" floor.
- **m10. `--surface:#fbf9f1` (tokens.css L11) is neither a `--pal-*` color nor a pure neutral.** Fix: use `--pal-cream` with a border, or `--pal-extra-1` at a tint via `color-mix`; or have Opus record #fbf9f1 as an allowed neutral in decisions/design.
- **m11. `.qa:hover` lifts a card that is not clickable.** start-here.css L14. Rule: hover effects must signal interactivity (interaction.jpg #02, purposeful). Fix: remove the hover shadow/border on `.qa`; the reveal button already carries hover.
- **m12. Reset button disables while focused.** reveal.js L4 sets `disabled` after click; keyboard focus stays on a dead button (Chromium keeps it as active element, keystrokes do nothing). Fix: after reset, `qs[0].querySelector("[data-reveal]").focus()`.
- **m13. Redundant state signals.** reveal.js L7 changes the button label AND `aria-expanded` (screen reader says "Hide answer, expanded"). Fix: keep a constant label ("Answer") with `aria-expanded`, or keep the label swap and drop `aria-expanded`. Also `role="status"` plus `aria-live="polite"` (build.py L56) is doubled; drop `aria-live`.
- **m14. Dead CSS.** start-here.css L8 declares `background` twice (vermilion then cream; cream wins). build.py L34 `pre()` unused. Fix: delete both.
- **m15. build.py writes without an encoding.** L80, L86, L99, L109 `open(...,"w")` and L102 `open(...).read()`; the output holds –, →, ✓, ↩, —. Fix: add `encoding="utf-8"` to all. L94 puts `link` into `href="%s"` unescaped (safe today, constants only); wrap in `html.escape(link,quote=True)`.
- **m16. Questions parser is brittle.** build.py L102-107 splits on `|` and unpacks `c[:6]`: a cell containing `|` or a row with fewer than 6 cells raises or mis-assigns. Fix: `assert len(c)==6, l` so it fails closed.
- **m17. Questions page shows raw slugs.** questions.html "belongs on: path-ahead". Fix: map slug to the page's display name ("Path Ahead").
- **m18. `.topnav a` has no pressed state, `.path a` and `.back` have hover but no focus-specific style beyond the outline.** tokens.css L53-55. Fix: add `.topnav a:active{background:rgba(241,238,225,.28)}`.
- **m19. `color-mix()` has no fallback** (tokens.css L46; start-here.css L17). On older browsers badge and answer tint vanish. Fix: put a plain `background:var(--surface-2)` line before each.
- **m20. tokens.css is loaded twice** (link tag in `page()` plus `@import` at start-here.css L1). Harmless; Fix: drop the `<link ... tokens.css>` in build.py L37.
- **m21. Popup does not re-position on resize/scroll** (footnote.js L16-18). Fix: call `close()` on `resize`.
- **m22. References links point to absolute file:// paths on Andre's laptop** (build.py L4, L13, L21). Works for him only; fine for this meeting, say so on the page. Fix: none needed if the site stays local.

## Interaction check against refs/rules.md (microinteraction sheet)
| rule | result |
|---|---|
| Button states (default/hover/pressed/disabled) | pass for `.btn`; nav and rail partial (m18) |
| Hover effects subtle, feel interactive | `.path a` pass; `.qa:hover` fail (m11) |
| Success feedback | reveal tick and green answer: pass |
| Fast 100-300ms | pass (120/200/300) |
| Purposeful / subtle / consistent | pass except m11 |
| Notification inform without interrupting | score `role=status`: pass (m13) |
| prefers-reduced-motion | pass |
| Keyboard operability | buttons pass; footnote preview fails (M1, M2) |
| ARIA reveal | pass (aria-expanded, aria-controls, hidden) |
| ARIA footnote preview | partial (role=dialog without focus management, m1, M2) |

## Accessibility (WCAG AA) summary
Fails: 2.4.7/1.4.11 focus on hero (M3); 2.1.1 footnote link unreachable by keyboard (M2); 2.4.1 bypass blocks (m2); 1.4.10 reflow on References at 320-375px (M6). Passes: text contrast (all small text uses ink/cocoa/jade), language set, headings in order (h1, h2, h3), landmarks (nav, main, aside, header, footer), color never the only status signal (word on each badge).
Not tested: screen reader output, 200% zoom, forced-colors mode.

## Questions
- Is #fbf9f1 an allowed neutral? decisions/design lists only `--pal-*` plus neutrals without naming them. (m10)
- Is reusing `decided`/`open` badge colors for [Sourced]/[Unverified] intended? (m5)
- Should the nav show unbuilt pages as disabled or as stubs? (M4)

## Skill gaps
- The named supermatt code-review skill is a git-diff review (needs a fixed point); there is no git repo here, so I applied its adversarial lens manually.
- interaction-design, design-critique and accessibility-audit were skimmed (first 2500 characters each), not read in full. Marked [NV] for any skill-specific criterion beyond the checks listed.
