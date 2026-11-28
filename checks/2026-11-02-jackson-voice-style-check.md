# Check: jackson-voice.md output style (2026-11-02)

Reviewer: fresh Sonnet helper, read-only. Draft: /private/tmp/claude-501/-Users-andre-richardson-Documents-jackson-richards-pv-arichards-battery-harness-pv-engineering-squire-dashboard/d251fa6f-a5c1-41e6-8499-a71272d3b513/scratchpad/jackson-voice.md

Verdict: NOT SOUND as is (one blocking finding; the rest minor).

## Passed
- Frontmatter (draft lines 1-5): name, description, keep-coding-instructions are all valid. output-styles.md:160 "All fields are optional"; nothing required is missing. name shows in the /config picker. keep-coding-instructions: true fits: output-styles.md:134 "Set `keep-coding-instructions: true` if you're changing how Claude communicates but still want it coding the same way."
- Text check by script: draft lines 11-48 equal Jackson's pasted block (transcript line 8247) line for line, ignoring trailing spaces, except the removed Vocabulary paragraph. Intro quotes (line 7) are exact substrings of his replies (transcript line 8285) and of Squire AGENTS.md:19.

## Blocking
1. Draft lines 50-56 "Response shape (from Rubrix Voice)" are not Jackson's words; he did not ask for them. They conflict with his rules:
   - Line 53 "Simple question: 1-2 sentences. Complex: a one-line summary then up to 5 bullets." vs draft line 15 "Give confidence (low/medium/high) and what would change your mind.", line 22-23 ranked flaws, line 45 "Layman's terms first, then expand."
   - Line 55 "Close when the answer is delivered. No summary of what you just said." vs battery-harness/AGENTS.md:83 "End every message with a section titled "Questions for you"."
   - Fix: delete lines 50-56. His rules then stand alone.

## Minor
2. Line 46 ends "Step-by-" (his paste was cut off). Keep verbatim and ask him for the rest; do not complete it.
3. Line 48 "For finance and health ... For politics ..." may belong to non-Claude-Code chats. Question for Jackson: keep or drop? Not decided here.
4. Line 7 "plain words win" is the author's gloss; his replies only say the rules are "for claude code agent chats". Also the quote omits the rest of the rule (AGENTS.md:19 "If a technical term cannot be avoided, say what it means in the same sentence."). Also "layman's" is a straight apostrophe in line 7; his paste uses a curly one. Fix: reword to his words, add the second sentence, copy the curly apostrophe.
5. Label schemes overlap and the style is silent: CLAUDE.md:9 [Sourced]/[Inference]/[Judgment]/[Unverified]; ~/.claude/CLAUDE.md:47 [VV]/[NV]; style line 21 "Label which is which." No change needed: ~/.claude/CLAUDE.md:6 "Closer repo/file instructions beat this file." Optionally ask Jackson which scheme wins for empirical vs value labels.
6. Hooks (global, so they also run in Squire): speak-style-gate.sh:47 logs a stderr line "no Bottom line: lead" on any reply of 15+ words or 2+ lines. This style leads with the position, so it logs on most turns. It never blocks (exit 0). The same already holds for Rubrix Voice, whose file has no "Bottom line" instruction. The only block is "Follow-up:" with no "Fix:" (gate.sh:52-53); the style never asks for a "Follow-up:" lead. speak-style-len-backstop.sh:16,24-25 logs answers over 200 words (drift audits will); log only. prism-redundancy-stop.sh (the blocking one) is not registered in ~/.claude/settings.json (only gate, backstop, stop-verify at lines 81, 85, 89). Fix: nothing to change in the style; expect log noise.
7. Selecting it: output-styles.md:100 Desktop app: "set the `outputStyle` field in a settings file"; whether Settings lists custom styles is not in the docs ([Unverified]). :110 the value is case-sensitive: "Jackson Voice". ~/.claude/settings.json has no outputStyle today. Terminal needs a restart to load the file.
8. Docs :193 other subagents run their own system prompt, so the style does not reach helpers. Docs :18 an output style does not guarantee behavior, so the "every 4th response" audit is not enforced.
