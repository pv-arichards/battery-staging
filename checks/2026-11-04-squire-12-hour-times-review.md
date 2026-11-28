# Review: Squire 12-hour times (clockEt)  2026-11-04
Verdict: FAIL (no wrong output found in clockEt itself; stale text and weak tests remain)
Commands run this turn (frontend/): `npx vitest run` -> 21 files passed, 347 tests passed, 0 failed. `npm run build` -> built OK, exit clean.
Machine zone: `date +%Z` = EST, TZ unset.

## Findings
1. MEDIUM  src/home/data/freshness.test.ts:40-45. Tests cannot catch a wrong zone. All three cases are in November (EST). This Mac is in Eastern, so an implementation using the browser's local zone (getHours) or a fixed -5 offset passes every test. No summer (EDT) case, no DST-change case. Fix: add EDT case (2026-07-01T16:00Z -> 12:00), the 2026-03-08 and 2026-11-01 boundaries, and run the file with TZ=Asia/Tokyo.
2. MEDIUM  src/home/data/mapper.ts:154 and src/home/data/README.md:25 still say Itinerary time is "24-hour". Now false. Fix: reword both.
3. MEDIUM  Side-by-side forms still differ in src/home. (a) pages.ts:158 Itinerary page rows use toLocaleString with no timeZone (browser zone, not Eastern) and AM/PM ("Tue, Nov 3, 10:00 AM"). (b) freshness.ts:11 formatEt gives "10:00 AM ET"; WidgetContent.tsx:52 strips it to "10:00 AM". The same meeting reads "1:30" in the widget and "1:30 PM" on the page, and the page can show a different hour than the widget if the browser is not Eastern. Contract says Eastern regardless of zone. Fix: route pages.ts through an Eastern formatter; decide with Jackson whether AM/PM is allowed anywhere (his "3:45" pick is for the digital clock, B368, spec.md:785; nothing in spec.md:367 or 785 covers the Itinerary rows).
4. LOW  Dropping AM/PM makes "1:30" ambiguous across a day (e.g. 1:30 AM vs PM). Scope is Jackson's pick for the clock only; applying it to meeting rows is an extension of it (mine, unlabelled). Fix: label it (mine) in the code comment and ask.
5. LOW  Comment URL (MDN formatToParts) was not fetched this review; unverified. The spec cites (B368, spec.md:785) are real (checked, lines 367 and 785). "finding Q9" is real (DL1-appendix-A-defects.md:105). The defect doc calls Q9 "STILL TO FIX in Piece 6", so Q9 is wider than this function.
6. LOW  src/data/fake.ts and components/tiles.tsx (old fake data, outside src/home) mix "7:40", "5:40 PM", "10:00". Out of stated scope.

## Checked and fine
- Midnight/noon: Node formatToParts with hour12:true gives hour="12" at 00:xx and 12:xx (EDT 04:00Z -> 12:00 AM; 16:00Z -> 12:00 PM). Never "0" or "24".
- DST edges (2026-03-08T06:59Z -> 1:59, 07:00Z -> 3:00; 2026-11-01T05:30Z and 06:00Z both -> 1:xx) correct. Repeated 1:xx on fall-back is inherent without AM/PM.
- AM/PM leak: parts picked by type, so no leak.
- Mapper tests: 13:30 -> 1:30 and 15:00 -> 3:00 match the new behavior (fixtures at 18:30Z and 15:00Z).

## Recheck (adversarial, 2026-11-04)
Verdict: PASS (all six first-review findings fixed or deliberately parked; two LOW leftovers below)
Commands run this turn (frontend/, real files untouched): `npx vitest run` -> 348 passed (1 skipped: geometry.test.ts:182, pre-existing, needs the Figma source JSON), 0 failed. `npm run build` -> built OK.
Pool: Vitest 5.0.5 CLI help says pool default is `forks` (node_modules/vitest/dist/chunks/cac.CLrZKo1g.js:928); vitest.config.ts sets no pool, so TZ in `env` applies. Proven by mutation, not just docs.
Mutations in a scratch copy (/private/tmp/claude-501/.../scratchpad/recheck, symlinked node_modules):
- Removed `timeZone: TZ, ` from the Itinerary page call (pages.ts:159) -> 1 failed: "Itinerary page times are Eastern, whatever zone the computer is in", got 'Fri, Nov 6, 12:00 AM' (that is Tokyo time, so TZ=Asia/Tokyo reaches the test workers). 346 passed.
- Mutation plus Tokyo line removed from vitest.config.ts -> 347 passed, 0 failed (this Mac is Eastern): the config line is what makes the test catch it. Config and test both needed; both present.
Fix check: 1 fixed (EDT cases freshness.test.ts:46-48 + Tokyo env). 2 fixed (mapper.ts:154 and README.md:25 now say 12-hour, no AM/PM). 3 fixed (pages.ts:159 has timeZone: TZ; AM/PM difference left open on purpose). 4 fixed (labelled "(mine: extension...)" mapper.ts:151, README.md:25). 6 out of scope, accepted. 5 not re-fetched by me (MDN URL unchanged, freshness.ts:34); still cited, not independently opened this recheck.

### Remaining findings
1. LOW  src/home/shell/time.ts:18-19, src/home/HomeApp.tsx:41,87, src/home/orbit/engine.ts:103-104, src/home/orbit/motion.ts:80-81. These use the computer's zone (getHours/getMinutes), not Eastern. Likely intended for the clock, greeting and night painting (wall clock where he sits), but stampFor's "last-refreshed stamp" sits beside Eastern formatEt in the same screen; if he travels, stamp and "Last refreshed ... ET" disagree. Not tested under Tokyo. Fix: ask Jackson whether the clock is local or Eastern; then pin with a Tokyo test either way.
2. LOW  pages.ts:159 still prints AM/PM while widget (clockEt) and stamps do not; left as open client question, so not a defect, but must stay on the question list.
No HIGH or MEDIUM found. Other date/time formatting in src/home/data (freshness.ts:11,29,35,43; mapper.ts:107 via formatEt) all pass timeZone: TZ.
