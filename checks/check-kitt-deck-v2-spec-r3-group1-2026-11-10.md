Verdict: FAIL (blocking 1 partly fixed, blocking 2 fixed; 1 blocking remains, 3 non-blocking)
Checker: fresh, read-only, no git. Date 2026-11-10. Opened this session: the spec (cat -n), the r2 receipt, reports/sections/5-docs.md, grep of reports/sections and kitt-catch-up.html for what "ADR" means.

Python check output (run this session):
  quote in 5-docs.md: True
  5-docs.md line 8 holds the quote with link https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850 ; the spec link href is the same URL; "ADR-0021" text present: True

| Item | Verdict | Exact quote | Why | Fix |
|---|---|---|---|---|
| r2 blocking 1: snippet repeats rejected wording | partly | `<a href="https://innotas.atlassian.net/wiki/spaces/PSP0/pages/8657993850">ADR-0021</a> (what "ADR" means: Not stated in the sources)` and rule text "Link text names the page in everyday words." | The rejected sentence is gone; context line now matches the spec's own fix; blockquote has a plain line under it. But the snippet breaks its own new rule: link text is "ADR-0021", not everyday words. A new hire must look up "ADR" and the footer says the meaning is not stated (grep of sections and the page found no source stating it). The spec's own Content-rules check would fail this slide. | Change link text to an everyday name, e.g. "the Fact Store design page" and keep the code "0021" only if needed; drop the "(what ADR means ...)" aside from a reader-facing line, or move it to the inventory. |
| Snippet unmarked comparison | not fixed | `it has to go in through this one door` and `the only door new information goes in through` | "door" is a comparison; Content rules say comparisons are marked "(comparison, mine)". Neither line is marked. | Add "(comparison, mine)" or drop "door" ("through this one route"). |
| Snippet words a reader may need to look up | partly | `What is the Fact Store for?`, `in the new product`, `"authoritative fact system of record and single write substrate"`, `ADR-0021` | Look-up list: "Fact Store" (a name, never explained on the slide), "the new product" (which product is not named; the source says Project 2030, the PlanviewOne rebuild), "ADR", "authoritative", "substrate" (these two are in the quote; the plain line covers them in meaning). "system of record" is explained in the context line: ok. | Name the product once ("the PlanviewOne rebuild, called Project 2030", source 5-docs line 8); say what Fact Store is in the context line; add "ADR" fix above. |
| Blockquote word for word + URL | fixed | `"authoritative fact system of record and single write substrate"` | Python: substring present in 5-docs.md line 8; URL identical. | None. |
| "(summary)" lines state only what source states | partly | `That way there is one copy everyone trusts as the real one.` | Source gloss: "the place treated as the true copy" (5-docs "System of record" bullet); "everyone trusts" is slightly added. "Every time anyone adds or changes information" renders "every platform write"; fair. "new product" is a loosening of "Project 2030 (the PlanviewOne rebuild)". Plain line "the only door" matches "single write substrate"; ok. Card bullets are "..." placeholders, so unchecked. | Say "treated as the true copy"; name the product. |
| r2 blocking 2: 20px unmarked | fixed | `body text at least 20px at 1280 wide (size mine, no source found; open question 8)` and `8. Smallest body text 20px at 1280 wide (mine, no source found): right?` | Marked mine, no source stated honestly, open question exists and matches. | None. |
| Decisions marked (mine) with open question | partly | `Rules the snippet shows (mine): any quote that holds a technical term gets a <p class="plain"> line ...` | The snippet rules are marked mine but have no open question; Q1-Q8 do not cover them. | Add open question 9: "Plain-line under technical quotes (mine): right?" |
| Nearby breakage: numbering | not fixed | `10. Plain words: ...` then `9. Understand as a new team member ...` | Criteria still run 8, 10, 9 (r2 non-blocking 4, unchanged). Markdown fence opens and closes correctly; criteria 1-8 intact. | Swap 9 and 10. |
| Nearby breakage: stale text | not fixed | `5. Contrast floor 4.5:1 (mine, source pending): right?` | Spec cites the WCAG source with PASS two sections earlier. | Reword "(mine; WCAG 1.4.3 source saved)". |

## What I tried to break
- Matched the quote and the link against 5-docs.md with python3: both match.
- Searched all section files and the page for any source stating what "ADR" means: none, so the footer aside is honest but leaves the reader stuck.
- Read the snippet line by line as a new hire, listing lookup words (above).
- Checked the "(comparison, mine)" rule against "door": breaks it.
- Checked fence, criteria order, Q-number vs criteria 6 reference to Q8: fence ok, Q8 ok, order broken.

## Not done
- Did not re-check the rest of the spec (other criteria, layout, colours); out of scope.
- Did not check the "..." card placeholders against any source (they are empty).
- Did not re-run contrast or WCAG checks.

PASS/FAIL: FAIL. Counts: 1 fixed blocking (20px), 1 partly fixed blocking (snippet), 1 new blocking-level defect (snippet breaks its own link-text rule / unmarked comparison), 3 non-blocking.
