Verdict: PASS

Scope: backups t4-line28b, t4-line26b, t4-line27b (before/after of lines 28, 26, 27 of piece-1-goal-sources.md).

## Checked and correct (opened this session)
- diff 28b -> 26b: only line 28 changed (28c28); the one change is the label, which gained `Battery AGENTS.md rule "Helpers run on Sonnet or Haiku";` between the answers-record cite and the URL.
- diff 26b -> 27b: only line 26 changed (26c26); the label changed from a bare `ˢʳᶜ (...)` to `ˢʳᶜ for the two rule quotes, meaning opened this session and matched, quote check not yet run (...)`. Body text identical.
- diff 27b -> 24b: only line 27 changed (27c27); label gained `the two Glean files in /Users/andre.richardson/Downloads;` at the start of its source list. Body text identical.
- Each file has 29 lines (wc -l on 28b and 24b).
- /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md line 53 is "### Helpers run on Sonnet or Haiku"; line 55 says "Every helper agent you start names its model and its effort level. Use Sonnet or Haiku only." The new line 28 source is true.
- Both Glean files exist in /Users/andre.richardson/Downloads: squire-contribution-digest-claude-implementation-brief.md (10362 bytes), squire-contribution-digest-feasibility.md (16249 bytes).
- Earlier blocking item (line 28 had no source for the helper rule): answered by the AGENTS.md cite.
- Earlier notes: line 26 note 1 (label vs "unchecked") answered by the label wording; note 2 (label spanning design parts) answered by narrowing the label to "the two rule quotes"; line 27 note 3 (brief not cited) answered by naming both Glean files in the label.

## Blocking
None.

## Non-blocking
- Line 27: "cover one feature" still rests on file titles/headers only; the label names the files but not a header line. Fix: optional, add "brief header" or the header line number to the label.
