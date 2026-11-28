# Cycle 3 fix check: tango-research-size-and-briefs.md (2026-11-20)
Reviewer: Sonnet, read only. File sha256 first 12 = dd7010ce38e4 (confirmed, matches).

## Fix 1 (count of cycle 2 fixes): fixed, one caveat
Cycle 2 receipt lists 5 Minor: 1 (BG/URL), 2 (AO + unmarked negative claim), 3 (author readings unmarked), 4 (scratchpad path), 5 (AI cut-off). New line 85 says "Important ones and 2 Minor are fixed ... Not fixed: BG, AO, AI".
- Minor 3: now marked ("(My reading: neither says in full or verbatim.)", "my reading: it is about verifying, not attacking"). Fixed.
- Minor 4: file lines 4-5 now say "pages saved in size-src/ ... brief-src/ beside it". Fixed in the tango file.
- Minor 1 (URL still absent: line 55 says "sub-agents page"), 2, 5: not fixed, and the line names BG, AO, AI as not fixed. 2 fixed matches.
Caveat: helper-briefs.md header still says the pages are in the scratchpad path ("Saved pages: /private/tmp/.../scratchpad/brief-src/"), which cycle 2 Minor 4 also named. "2 fixed" holds only if Minor 4 is counted for the tango file alone. Exact fix if wanted: change that header line in helper-briefs.md to research/2026-11-20-size-briefs/brief-src/.

## Fix 2 (Opus 5.5 quote): fixed
Line 72 now quotes the full clause with "at each end of turn", gives the pointer (brief-src/prompting-claude-opus-5-5.md line 61), says it has no entry in helper-briefs.md, and states a side ("on the side of using a separate checker", marked my reading).
Source line 61: "You can also state the completion condition up front and have a separate, smaller model check the conversation against it at each end of turn, returning its reason as the next user message when the condition isn't met." Quote is a verbatim prefix; line number is correct (sed -n 61p).

## Fix 3 (Sonnet 5.5 sample prompt): fixed, one small scope omission
"applies at" is gone; both lines now say "offered in its section on thoroughness at xhigh and max effort", matching the source heading "Thoroughness at `xhigh` and `max` effort" and "If you do want that extra thoroughness ... add this to your system prompt". Cost result is now given: "cut session cost by about a third, with no change in quality", verbatim.
Source: "In testing on coding tasks at `max` effort, this stopped the model from launching reviewer subagents and cut session cost by about a third, with no change in quality."
Remaining (small): the file says "in testing" but drops "on coding tasks at max effort", so the scope of the measurement is lost. Exact fix: write 'reports that in testing on coding tasks at `max` effort the prompt "cut session cost by about a third, with no change in quality"'.

## What I tried
- Hash check; read the diff; read the cycle 3 receipt Important 1-3; read the cycle 2 receipt in full.
- Compared each Minor 1-5 to current lines 4-5, 17, 54-56, 59, 85 of the file.
- Read source lines 61 (Opus 5.5) and 55-63 (Sonnet 5.5) directly.
- Looked for new errors in the changed lines; found only the two small items above.
