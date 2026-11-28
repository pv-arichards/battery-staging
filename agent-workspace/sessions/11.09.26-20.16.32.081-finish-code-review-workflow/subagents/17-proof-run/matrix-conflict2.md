# Decision matrices for conflict 2 (grader reasons before it scores), 2026-11-10
Facts gathered first:
- Anthropic, develop-tests doc (research S1, saved s1.txt): "Use a grader model with thinking on, so that it reasons before it produces an evaluation score."
- meaning.js runs `JUDGE = { model: 'sonnet', effort: 'medium' }`; answer shape lists verdict then reason (research Q13, Q14).
- The 1b-5 helpers ran on claude-sonnet-5-5 (run wf_95f4290e-fda, helper transcript "model" field). 1 of 4 helper transcripts holds a thinking block; the other 3 show only the answer.
- claude-api skill, thinking table: Claude Sonnet 5.5 "Omitting thinking: Runs adaptive"; disabled thinking "returns 400". Effort "Controls thinking depth"; "Use a minimum of high for intelligence-sensitive work".
- No source found that says a model fills answer fields in the listed order (searched: claude-api skill, workflow-authoring skill, research S1/S2).
- Effort medium was my pick ("One fresh Sonnet checker (effort medium, mine)", plan "Piece 1b in detail"), not Jackson's.

Matrix cool-moon-606 (criteria mine, includes cost): leave 107, both 73, effort high 68, reason first 54. Two runs identical.
Not used for the recommendation: 2 of its 4 criteria (token cost, keeps 1b-5 proof) are cost, and AGENTS.md "Never take a shortcut" says cost is reported as a fact, never used to justify cutting a step.
Matrix fast-core-762 (criteria mine, quality only: fit to Anthropic advice 5, rests on documented behaviour 4, chance of new mistakes 2): effort high 98, both 73, leave 60, reason first 48. Two runs identical (disagreement score 0).
