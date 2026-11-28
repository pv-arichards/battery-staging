# Check: trainreview rule change in AGENTS.md

Verdict: PASS
Blocking count: 0

Model: Haiku 5.5, effort low (helper). Read-only except this receipt.

## Inputs
- Backup: /Users/andre.richardson/Documents/jackson-richards/backups/AGENTS.md.before-2026-11-10-trainreview
- Current: /Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md
- Quote source: /Users/andre.richardson/Documents/jackson-richards/agent-workspace/sessions/11.09.26-20.16.32.081-finish-code-review-workflow/memory/jackson-answers-record.md (line 412)

## (A) Only one rule changed
diff output: one changed line, 63c63 (the "Plans pass review in three rounds at most" rule). No other line differs. PASS.

## (B) New sentence and quote
- grep -F "Each review round is a run of the review train (bat-code-review-workflow, from its contract station on); never review a plan or any work with reviewers launched by hand." : found on line 63. PASS.
- grep -F "utilize the steps of the code review workflow to review your work because the way you do it is asinine" : found on line 63. PASS.
- Note: the sentence sits after the fragment "then run the review:", so the text reads "then run the review: Each review round is ...". Non-blocking wording issue.

## (C) Quote matches the source
- grep -F of the same quote in jackson-answers-record.md: found on line 412, exit 0. PASS.

## (D) Removed sentences absent
- "round 1 uses several reviewers at once": not found (grep exit 1). PASS.
- "review with several reviewers at once": not found (grep exit 1). PASS.

## Non-blocking observations
- Wording: "then run the review: Each review round..." uses a colon followed by a capital letter. Fix: rewrite as "then run the review. Each review round..." (Jackson's wording preserved in the quote).
- The round-1 reviewer description (one reviewer per checklist part plus one attacking the prototype) was removed with the old sentence. Fix: Jackson to confirm whether that detail should be kept. Question for Jackson, not decided here.
