# What is still wrong in the deck (2026-11-10)

2026-11-10: fix 1 has since been made for kind A on Part 2 slides s2-4, s2-5, s2-6, s2-7, s2-11, s2-13, s2-16, s2-17 (PM, Ryan Niemeyer, Ryan Baumgardner, Shawn Lacroix); the list below was written before it and is not yet updated. Fix 1 waits on Jackson's look.

Made from seven rechecks, one per old failing check, each by a separate Sonnet helper (high effort) that only read. Their full notes are in `receipts-recheck/`. Nothing in the deck was changed.

Labels: ˢʳᶜ = I checked it myself against the deck file or source page this session. ⁱⁿᶠ = a helper found it and I did not check it; the fix for each is the same: I open the slide and its source before changing it.

## The old blocking problems

All 23 are gone from today's deck.ⁱⁿᶠ (Helpers' counts: section e 1, section f first half 1, section f second half 2, section g 2, frame slides 7, word list 6, whole deck 4. I confirmed five of them myself: s2-16 now says "described the plan for checking access"; s1-27 now shows both sides on ADR-0030; s2-5 now says "is calling it the"; no slide says "settled on"; no slide says "ontology router".ˢʳᶜ)

No fresh checker has passed the deck as a whole. These rechecks only looked at what the old checks had named.

## Still wrong, by kind

### A. Marked "Not stated in the sources" when the sources do state it
- "PM" on s2-11, s2-13, s2-16, s2-17, s3-15.ˢʳᶜ The source page says: "PM: Bhavin Patel (product manager; ...".ˢʳᶜ
- "Ryan Niemeyer" on s2-5, s2-6, s2-7 and "Ryan Baumgardner" on s2-6.ˢʳᶜ The source page says: "Ryan Baumgardner ( Ryan B ) is front end; Ryan Niemeyer ( Ryan N ) is back end".ˢʳᶜ
- "Shawn Lacroix" on s2-5, s2-6, s2-7.ˢʳᶜ A helper says the org page lists him as "Member".ⁱⁿᶠ
- "ps-p0" on s2-27.ˢʳᶜ A helper says the glossary draft defines "PS-P0"; whether it is the same thing is not settled.ⁱⁿᶠ
- Size of this kind: 109 of the 538 word-panel entries start with "Not stated".ˢʳᶜ A helper checked the 30 words marked that way on the most slides; all 30 are used on the source page. The label means "the meaning is not given", but it reads as "the word is not in the sources".ⁱⁿᶠ

### B. Words that say more, or other, than the source
- s2-3: Topaz is called "a product named in ADR-0008".ˢʳᶜ The source does not call it a product.ⁱⁿᶠ
- PlanviewOne is called "the product Project 2030 rebuilds"; "product" is not in the quoted source.ⁱⁿᶠ
- s1-16: "In that transcript KITT said" and "Two notes differ."ˢʳᶜ The source page has neither.ⁱⁿᶠ
- s2-30: "Elijah said he did not remember 3 or 4"ˢʳᶜ, while s2-6, s2-11 and s3-8 say "disputed", as the source page does.ⁱⁿᶠ
- s2-17: Chris Hennig's reply lost "(indirectly through the ontology router)".ⁱⁿᶠ (No slide has the words "ontology router".ˢʳᶜ)
- s2-16, s2-17: "Nebula is a team: Insight Engine, Ontology Mapping"; the sources do not say how those relate.ⁱⁿᶠ
- s2-27: Runtime shown with "(no label shown)"ˢʳᶜ; the linked file labels it "back end".ⁱⁿᶠ
- s1-4 says "one policy or two"; s2-11 says "one, two or four".ⁱⁿᶠ
- s0-3 footer names "section 9" but nothing on the slide comes from it.ⁱⁿᶠ
- Fact Store term puts quote marks and "(ADR-0021)" around the catch-up page's wording, not ADR-0021's own.ⁱⁿᶠ

### C. Missing everyday-words line or unexplained word
- s2-28: "Ryan Niemeyer's own words" has no "In everyday words" line; "pushing for something end to end" is unexplained.ⁱⁿᶠ
- s2-17: the quote "Is this a user or system determined field?" is only retold.ⁱⁿᶠ
- No meaning given for: "Teams" / "Teams transcript" (several slides), "commits" (s2-22), "wrapper" (s2-5), "tenant" (s2-10), "walkthrough", "HTML guide", "SDK, LLD, HLD" (s3-18).ⁱⁿᶠ
- "Jackson" and "you" are mixed for the same person (s1-18 against s3-12; s1-13 against s3-16).ⁱⁿᶠ
- s2-12 POC: shows the draft's "proof of life" and your "probably proof of concept"ˢʳᶜ; it still does not say what Elijah meant.ⁱⁿᶠ

### D. Look
- 36 of the 70 right-hand panels hold more than fits and must be scrolled.ˢʳᶜ (script count) ACCEPTED by Jackson 2026-11-10: "Scrolling is fine". Not a fault to fix.
- The big numbers 1, 2, 3 sit across the top edge of their cards: seen on s2-12ˢʳᶜ; helpers report the same on s2-9, s2-15, s2-16.ⁱⁿᶠ
- Large empty areas: s3-14ˢʳᶜ; helpers report s1-6, s1-10, s2-14, s2-18, s2-19, s2-21, s2-25.ⁱⁿᶠ
- s2-29: a stray extra quote mark, `Facts Mutation Store""`.ˢʳᶜ
- On the 3440-wide screen the slide sits in the middle with dark bars left and right.ˢʳᶜ

### E. Links
- 63 source links in the deck point to files on this Mac (`file:///`), so they open only here.ˢʳᶜ

### F. Small or optional (the old checks said so)
- s2-16 uses a numbered layout for three unrelated items.ⁱⁿᶠ
- Two long side-by-side points on the frame slides (60 and 57 words).ⁱⁿᶠ
- The record files that trace each slide to its source are older than the slides.ⁱⁿᶠ
- 14 smaller word-list notes (list in `receipts-recheck/word-list.md`).ⁱⁿᶠ

## Not checked by anyone today
- Slides the old checks never named.
- Whether every point on the source page appears in the deck.
- The pictures at the 3440-wide size, beyond the two I opened.
- Whether a fresh build makes the same file.
