# Rules Jackson keeps repeating, and which a mod can enforce

2026-11-04. A candidate list only. Nothing here is approved or built; each item needs Jackson's yes in the grill.

Sources: every memory file in `~/.claude/projects/-Users-andre-richardson-Documents-jackson-richards/memory/`, read in full this session; the mod API types file (2.1.317); `examples/tool-call.ts`.

Each mod tool used below appears in the docs:
- **Refuse a tool call with a reason:** `on('tool.call', …)` returning `{ deny }` (`examples/tool-call.ts`).
- **Tell who sent a message:** a mod reads `e.origin.kind`, and "no hook sets one" (types, `PromptOrigin`). Unproven in the desktop app: test which tag his messages get.
- **Hold a reply before it shows:** `turn.step` (types, `TurnStepTextChunk`). Unproven: a crash during the hold. See spike 1.
- **Second-model judge:** `$.model.complete` (reference.md).

How each rule is enforced:
- **Program:** a fixed check, same result every time.
- **Judge:** a second model answers a narrow question.
- **None:** a mod can't enforce it.

| # | Rule (memory file) | His words (quoted in the file) | Layer | What the mod does |
|---|---|---|---|---|
| 1 | Never the client / ask before building (`never-the-client`, `ask-before-building`, `build-in-vetted-partitions`) | "You are not the client" | Program | Refuse file writes and build commands until a spec he approved exists. Only a message tagged as from him counts as approval. |
| 2 | Git writes need his yes (`git-writes-need-jacksons-yes`) | "any write commands to anything to git i must approve" | Program | Refuse `git commit/add/push/...` unless his last message approved that exact command. |
| 3 | Helpers on Sonnet or Haiku, model and effort both set (`helpers-sonnet-or-haiku`) | "launch any agents other than Haiku or Sonnet ... you must let me know" | Program | Refuse an agent launch with no model, an Opus model, or no effort. **Broken this session:** I launched 4 helpers with no effort set. |
| 4 | No co-author lines (`no-coauthor-lines`) | "co-authored and no reply at Anthropic pieces are to be removed" | Program | Refuse a commit or PR body containing `Co-Authored-By` or `noreply@anthropic.com`. |
| 5 | No "you're right", no apologies, no codes like T20/Q3 (`talk-simply`; 2026-11-04 chat) | "dont say. youre right"; "never hear you apologize"; "i dont speak in numerals and codes" | Program | Hold the reply, block it if it contains those phrases or code labels, and name the line. |
| 6 | Fewest words (`talk-simply`) | "in as few words as possible" | Program + judge | The program blocks replies over a line cap. The judge asks "can any sentence be cut without losing a fact?" |
| 7 | Mark every claim ˢʳᶜ or ⁱⁿᶠ (CLAUDE.md; 2026-11-04 chat) | "I'm not seeing you source anything" | Program + judge | The program blocks a factual paragraph with no mark. The judge checks that ˢʳᶜ points at something opened this session. |
| 8 | No source, no claim; never guess (`sources-only-no-training-data`, `work-from-the-record`) | "Do not use your training data for a single thing" | Program | The mod keeps a list of files and pages actually opened this session, and a ˢʳᶜ citing one not on the list is blocked. |
| 9 | Read everything first (`read-everything-before-replying`; CLAUDE.md) | "Read HANDOFF.md in full before doing any work" | Program | Refuse the first file write or build step of a session until the required files have been read (the mod sees each read). |
| 10 | Load the skill before the work (`figma-skills-first`, `follow-invoked-skill-exactly`) | "use the skills to guide what you do" | Program | Refuse Figma tool calls until the `figma-use` skill has loaded this session. Other tool/skill pairs can follow the same pattern. |
| 11 | One question per message, ending "My guess: …" (`questions-with-a-guess`, `interview-format`) | "continue to be suggestive like this" | Program + judge | The program blocks a reply with two or more questions, or a question with no "My guess". The judge checks each option has pros, cons and a fix. |
| 12 | Battery capitalized; KITT, not Kit (`battery-is-a-proper-name`, `team-is-kitt`) | "Battery is to be capitalized"; "its KITT not Kit" | Program | Block "battery" in lowercase in prose (paths exempt) and "Kit" as the team name. |
| 13 | Aliases in tracked files (`alias-only-tracked-files`) | "any file that is tracked must alias what's in the alias map" | Program | Refuse `git add`/`commit` of a file containing a term from the alias map. |
| 14 | Self-made decisions marked (mine) and turned into questions (`never-the-client`) | "Mark any decision that you create as yours" | Judge | The judge asks "does this reply state a choice Jackson didn't make, without marking it (mine)?" |
| 15 | Tests trace to his asks (`tests-prove-jacksons-asks`) | "Whatever I agreed upon is what these tests are to ensure" | Program, partly | Refuse writing a test file whose tests don't each name a source line. |
| 16 | Plans: three drafts at most (`plans-three-drafts-max`) | "It should not take you more than 3 at the extreme" | Program | Count the checker runs on one plan file, and stop with a report at the third failure. |
| 17 | Voice rules: own view first, confidence, no praise, evidence vs pressure (`jackson-voice.md`) | His standing rules | Program + judge | The voice enforcer plan (`drafts/voice-enforcer-plan.md`). |

## A mod can't enforce these (judgment only)

- **Taste and design quality** (`taste-baseline`, `inventive-layouts-not-generic`, `design-first-not-content-first`). Fix: keep TASTE.md current and add a design review step done by a separate agent.
- **Adversarial thinking quality** (`adversarial-collaborator`). Fix: a required challenge step before any plan reaches him. The mod can check the step ran, but not that it was good.
- **Asking the right questions.** Fix: the grill skill, run by him.

## Open risks (each needs a test before building)

- **His messages might not get the "from the user" tag in this desktop app.** If not, rule 1's approval check needs another way to know a message is his. Fix: log the tag on one message.
- **Checking phrases in replies (5, 6, 11, 12) is the same kind of text check that leaked in v0.5.** These are only checks that a phrase is present, which is narrower than v0.5's absence checks (my inference). Fix: tricky test cases for each before use.
- **Too many blocks would make the session unusable.** Fix: add rules one at a time, and add none until his yes.
