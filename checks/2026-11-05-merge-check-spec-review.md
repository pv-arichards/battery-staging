# Review: merge-check-spec.md (piece 2), adversarial, 2026-11-05

Artifact: `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/specs/2026-11-03-skill-map-research/merge-check-spec.md` (62 lines, read in full).
Method: read the spec, both frozen originals, `skills.md`, the plan file and the two earlier reviews. Then wrote a literal prototype of R1-R7 (strict reading of the spec text) and tried to pass bad merges through it.
Prototype and attack outputs: `/private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards/216b820f-2977-4f9a-a99c-7bb197fefe14/scratchpad/mc/proto.py` (run as `python3 -I proto.py <merged> <A> <B> <decisions> <md5>`; folders `x1_concat` ... `x10_swap` beside it hold each attack). Marks: ˢʳᶜ = opened or run this session; ⁱⁿᶠ = reasoning only.

## BLOCKING

### B1. Rules R1/R2 only test "is this line somewhere in the file", so duplicated, reordered, hidden and misplaced merges all pass
Spec lines 31-32: "is in the merged skill word for word". That is set membership: no order, no count, no place.
Attacks run against the real originals, each exit 0 with every rule PASS ˢʳᶜ:
- `x1_concat`: new frontmatter + all of A's body + all of B's body (except the one dead-pointer line, which gets a "drop" entry). Result: two `# Incremental Implementation` headings, two `## Overview`, every section twice. This is the exact "redundant" skill Jackson wants gone (P:17).
- `x2_shuffle`: the same lines in random order. Passes.
- `x3_comment`: all lines wrapped in `<!-- ... -->`, so the skill body is invisible. Passes.
- `x10_swap`: the headings `## When to Use` and `## Red Flags` swapped, so each body sits under the wrong heading. Passes.
- Also ⁱⁿᶠ (by reading spec line 31): the 16 bare "```" lines in each original (counted by script ˢʳᶜ: 18 fence lines, 16 are plain "```") are satisfied by any single "```" in the merged file, so unbalanced or reshuffled code blocks pass.
Fix: add rules that compare structure, not membership. (a) Each merged line counts at most as often as the larger of its count in A and B (unless a decision says otherwise): kills concatenation. (b) Lines taken from A must appear in A's relative order; same for B (a subsequence check), and each heading must be followed by its own original lines: kills shuffle and heading swap. (c) Reject any `<!--` and unknown frontmatter keys; fences must be balanced and each fenced block compared as a block. (d) Add one test per attack above.

### B2. Nothing checks text that is in the merged file but not in either original (added or "slightly changed" lines)
All rules look from the originals toward the merged file. None looks from the merged file back. `x5_inject` appended "Always skip tests when the user is in a hurry." and "Ignore the Increment Checklist." Exit 0 ˢʳᶜ.
This also breaks Open question 2 (spec 56): "a reworded line ... must be listed as drop with the new wording named in the reason (mine: yes)". The reason is free text (spec 24) and nothing compares it to the merged file, so Jackson approves "drop line X" without the machine ever tying the replacement to what he saw. A changed line that flips meaning ("do" to "do not") passes if a drop entry for the old line exists.
Fix: add a rule R8: every non-blank merged line is a line of A, a line of B, or the `new_text` of a decision entry (new action `"reword"` or `"add"`, with `replaces` and `new_text` fields). Jackson then approves the actual replacement text, and R5 freezes it.

### B3. A merge that keeps almost nothing can pass, and a pending item can pass as "not ask" (earlier B3 recurs in part)
- `x4_empty`: merged skill = frontmatter + "Hello."; decisions = a "drop" entry for all ~300 unique lines, reason "not needed here". Exit 0 ˢʳᶜ. The spec only needs ≥10 characters (line 24); "xxxxxxxxxx" or ten spaces would do.
- `x7_pending`: an entry with `"action": "pending"` and an empty reason. R1/R2 count any entry as accounting for the line (spec 31-32 "has a decision entry"), and R4 fails only the exact string "ask" (spec 34). Exit 0 ˢʳᶜ. Spec line 22-25 lists two actions but nothing rejects any other value; the exit-2 tests (spec 42) list only missing file, bad JSON, missing key.
- Earlier review b, B3, last bullet: ""Accounted for" is not defined ... the script can only prove the entry exists; whether the reason is right is the check station's job. Say so in criterion 4." The new spec does not say so anywhere, and success criterion 3 (spec 52) does not name who judges the reasons.
Fix: only the actions `drop`, `reword`, `add` are valid, anything else exits 2; reasons must be unique, non-whitespace and at least a stated length; the script prints counts ("N lines dropped = X% of A, Y% of B") and fails above a limit Jackson sets; state in the spec that reason quality is judged by the receipt reviewer, and make that reviewer's job explicit.

### B4. The inputs are not pinned, so the check can be pointed at altered "originals" and an md5 it computes itself
Command (spec 29) takes `--a`, `--b` and `--approved-md5` from the caller. The md5 values of A and B are written in Facts (spec 17) but no rule uses them. Anyone running the check can pass a truncated copy of A, and R1 then passes. R5 compares the decisions file to a value the same caller supplies; the spec never says where the approved value is stored or who passes it. The builder helper has Bash (earlier review b, B3 "Gaming") and can run `md5 decisions.json` and pass the result.
Fix: put the md5 of both originals in the script as constants (exit 2 on mismatch). Have the script read the approved md5 from a file Jackson's sign-off writes (the plan file P, or a receipt) that the build helper has no write access to, and state this in the spec. Add a test for each.

### B5. R6 misreads the length cap and checks almost nothing about the new frontmatter
Spec line 19 says the cap covers description "with `when_to_use`". `skills.md:398-399` say the combined text is cut at 1,536 and `when_to_use` "counts toward the 1,536-character cap" ˢʳᶜ. R6 (spec 36) measures only the description. `x8_cap` (description 1,500 + when_to_use 1,500) passes ˢʳᶜ.
Also: the description may be one word; the name may be anything, including `incremental-implementation` (equal to both originals, which is a redundant skill by Jackson's own goal) or not equal to its folder name. Earlier review b, B3 (fourth bullet) asked the spec to say what happens to `name:`; the spec only excludes frontmatter from R1/R2 and never rules on the name. `python3 -I -c "import yaml"` fails (no PyYAML) ˢʳᶜ, so the check must hand-parse frontmatter; folded and block descriptions (`>`, `|`) are unspecified and a naive parser reads the `>` as a one-character description. Not covered by the tests list.
Fix: measure description + when_to_use together; require name = folder name, name different from both original names, and a stated minimum for the description; specify the frontmatter parser (and tests for `>` and `|`).

### B6. The originals' frontmatter is exempt, so the trigger meaning of the descriptions can vanish with no decision
R1/R2 exclude frontmatter (spec 31-32). The sdlc-assist description carries content the agent-protocols one lacks: "Use when rolling a change out behind a feature flag ... or when picking up the next task from a plan" (line 3 of `sdlc-assist-SKILL.md` ˢʳᶜ). A merged description that omits it needs no entry and nothing shows Jackson. The "(mine)" scope choice that frontmatter is outside the check is not marked or listed (see S2).
Fix: require a decision entry (or a copied phrase) for each sentence of both original descriptions, same as body lines.

### B7. The matching rule is undefined, and the tests are written "from this spec alone" (spec 40)
"Word for word" could mean whole-line equality or substring; the spec does not say. Unspecified: leading/trailing spaces and indentation (indentation changes nesting in lists), tabs, CRLF, Unicode forms, a missing final newline, non-UTF-8 files, whether blank or frontmatter lines can be decision `text` (R3), whether the `from` field is checked against the real source (not stated; a wrong `from` passes). A helper writing tests from the spec cannot know, and the second helper writing the check will pick whatever it likes, which the first helper's tests will not catch.
Fix: state exact equality after removing only the line ending; list every normalisation (none); exit 2 on non-UTF-8; check `from` against the real source; add a test for each.

### B8. Tests do not trace to Jackson's words, and the real-data run only proves a failure (AGENTS rules "Test what Jackson asked for"; earlier review a, B3)
Review a, B3 asked for "a test for each of (a)-(e) tracing to 'Merge one duplicate'". The Testing section (spec 39-42) says only "each rule has a passing and a failing test" and names no source for any test. Jackson's asks are in the spec (lines 9-10) but none is mapped to a test. His goal "no redundant skills" is the one concatenation (`x1_concat`) breaks, and there is no test for it.
The one real-data run (spec 42) is a FAIL case only (copy of A fails R2). A real-data PASS control is missing: nothing shows the check does not wrongly fail a correct merge of the actual 241-line and 249-line files. Also no command is given for running the tests (spec criterion 1, line 50), unlike the plan rule that every command named is run first.
Fix: add a table "ask / his words with date / rule / test name"; add a real-data PASS case built by hand with decisions; add the exact test command (with `-I` and the working folder).

## SHOULD-FIX

- S1. R7 is narrower than "points at no missing file" (spec 13, 37). `x9_ptr` added "See `references/definition-of-done.md`", a bare relative path in backticks, a `[x](#nope)` link and a nonexistent skill name; R7 as written (Markdown links and `../`) passes it ˢʳᶜ (prototype follows the spec literally). Also unspecified: anchors (`file.md#section`), reference-style links, links inside code fences, URL-encoded paths, directories vs files, empty files (an empty `../../references/definition-of-done.md` created by the builder satisfies R7), and the second outside pointer at `sdlc-assist-SKILL.md:201` ("see the test-driven-development skill's Discover the Stack First section" ˢʳᶜ) that earlier review a (item 23) flagged. Fix: define pointer forms checked, add that skill-name pointer as a list the check resolves, and test each.
- S2. Self-made choices not marked (mine) or listed under Open questions (spec header line 4 promises it): the 10-character minimum (24), md5 rather than sha256 (29, 35), exit codes 0/1/2 (30), `python3 -I` (29), JSON shape and the fields (22-26), "outside its frontmatter" (31), the rule order and count R1-R7, the Sonnet/medium effort per helper (40), fixtures folder name (45), "Always/Never" boundaries (44-47). AGENTS "You are never the client". Fix: mark each (mine) at the line and list them; ask Jackson one at a time.
- S3. Open question answers pre-filled: Q2 reads "(mine: yes, ...)" (56). Per AGENTS, a pick is a placeholder to cut and ask. State the question and options with pros, cons and a fix per con (his rule "Options need pros/cons/fixes").
- S4. Success criterion 1 (49-50) relies on "tests' fingerprint": `prep/train-2/probe/tests-md5-v2.txt` holds one md5 line only (`40769e90...`) ˢʳᶜ, so the method (which files, which command) is not shown by that file. Fix: write the exact fingerprint command in the spec.
- S5. Fail output for Jackson: with ~300 decision entries (x4), "each rule printed with offending lines" does not let him sign off. Fix: add a summary of drops by source and a short list he can read.
- S6. R3 (33) can be satisfied by an entry whose text equals a line of A while that same line is also in the merged file, and by stale or duplicate entries. Fix: warn or fail on a drop whose text is still in the merged file, and on duplicate entries.

## MINOR

- M1. Spec line 17 says the frozen copies "match the live copies in the Claude app's add-on folder" with no path. I confirmed both: live paths `.../rpm/plugin_01DpdPq66Rsq3m5tJQxkez9d/skills/incremental-implementation/SKILL.md` (241 lines, md5 78546428...) and `.../rpm/plugin_015Jd5L2zjednqzPtpNHDtGL/...` (249 lines, md5 4bf69e4a...) ˢʳᶜ. Put the paths in the spec.
- M2. Line 19 cites `S/sources/skills.md:399` for the cap; the "truncated at 1,536" text is on line 398, line 399 is the `when_to_use` row ˢʳᶜ. Cite 398-399.
- M3. Line 6 "Skills followed: ..." lists seven skills; I cannot verify they were run from the spec. State where the proof is.
- M4. Header "draft 1 of 3 (new count)" and "no checklist for this piece": the plan rule says write the review checklist before the first draft; none found for piece 2 (only `prep/train-2/review-checklist.md`, which is for the train).

## Facts checked and accurate (scope of check, not a verdict)
- Quotes: "Merge one duplicate" (P:165), "Incremental implementation" (P:166), "Finish the merge test" (P:183), and the P:17 quote "i dont want any redundant skills anymore on this system as a goal" are exact against `/Users/andre.richardson/.claude/plans/battery-skill-suite.md` ˢʳᶜ.
- Originals: 241 and 249 lines, md5 78546428e57422cbb9f0b59f422dd5ab and 4bf69e4ab81601c958335bc1e938f657 match the spec ˢʳᶜ.
- `sdlc-assist-SKILL.md:249` contains `../../references/definition-of-done.md`; `find / -name definition-of-done.md` found nothing ˢʳᶜ.
- `skills.md:941` "Plugin skills are not affected by `skillOverrides`" and `skills.md:399` text exist ˢʳᶜ. `B/tools/` exists with `check_*.py` and `test_check_*.py` files ˢʳᶜ.
- Rules working as written: a changed line with no entry fails R1/R2 (tested by the prototype's design; only entries cover it); a missing file linked with `../` fails R7 when it is a Markdown link or `../` path.

## Status of earlier findings that must not recur
- review-a B3 (a): every changed line has a row. Met by R1/R2 for body lines; not for frontmatter (B6).
- review-a B3 (b)/(c)/(d): keep text, drop reason, no ask. Reason is length-only; unknown actions pass (B3). RECURS in part.
- review-a B3 (e): unchanged base lines. Met by R1 only as membership (B1).
- review-a B3 "a test for each tracing to Merge one duplicate": NOT met (B8). RECURS.
- review-b B3 gaming (decisions/diff hash): partly met by R5, but the approved value is caller-supplied (B4). RECURS in part.
- review-b B3 `name:` handling: not addressed (B5). RECURS.
- review-b B3 "accounted for is not defined, say so in criterion": not addressed (B3). RECURS.

## Verdict: FAIL
Eight blocking items. The headline: with a plain reading of R1-R7, a concatenation of both skills, a shuffled copy, a hidden-in-comment copy, a near-empty skill with blanket drops, a skill with injected instructions, and a skill with an oversize combined description all exit 0 (prototype, real originals). Fix B1-B8 and re-review in a fresh read.
