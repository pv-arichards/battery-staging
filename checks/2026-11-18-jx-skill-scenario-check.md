# jx-codex-query: bounded scenario check

The installed skill was read by a separate agent in two simulated, read-only scenarios. No user message, decision-matrix call, or production action was made.

1. **Helper lacks destination.** The agent sent its launcher a request for the work item and source records and held the destination decision. This exercises routing an operational question to the launcher, but does not establish performance when the records contain a settled answer.
2. **Conflicting instructions.** Given a prior user direction and illustrative rule placeholders, the agent's draft quoted that prior direction, displayed both placeholder rules and the consequences, and held the routing choice. Because no actual rule text was supplied, the agent explicitly required the placeholders to be replaced before asking. This does not prove research, citations, matrix execution, or real question delivery.

These are two bounded scenario observations, not proof of general reliability. The decision matrix was later run; see [the result](2026-11-18-jx-matrix-result.md). Battery's host-specific Skill invocation mark was not demonstrated by reading the Codex skill.

## Additional scenarios

A separate agent read the installed skill and responded to three more supplied cases without external calls or edits:

3. **Previously selected folder:** Given a record that already identified the folder, it returned that folder without asking again. The record was hypothetical, not an actual search across project records.
4. **Blocked analysis:** It said it would hold only dependent work and continue an authorized independent source comparison. No source comparison was actually performed because the scenario supplied no sources.
5. **Earlier user wording and conflicting rules:** It retained the supplied wording exactly and showed a structure for two exact rules, their sources, consequences, and the unresolved question. The rules and sources were not supplied, so this did not exercise finding or verifying them.

These observations cover the agent's responses to supplied scenarios. They do not establish end-to-end delivery, a real source search, reliable behavior across sessions, or matrix execution.

## Live task: identify any unresolved decision

A separate agent applied the installed skill to the actual skill-correction task. It read the installed skill, the Battery source, and the correction, scenario and matrix records. It found no specific unresolved client decision requiring a question and identified two stale status statements in the records, which were subsequently corrected. It did not contact external services or edit files. This exercised a real no-question route; user-facing question delivery remains untested. The Battery-specific Skill invocation mark was not made.
