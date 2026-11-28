# deep-learn-guard v0.5: design

**Rule:** fail closed. When the guard can't establish that a reply meets Andre's standard, the reply is blocked or rejected. Nothing passes by default.

**Sources:**

- **REF**: the hooks reference, `code.claude.com/docs/en/hooks.md`. Line numbers refer to the copy fetched on 2026-09-24.
- **GUIDE**: `hooks-guide.md`.
- **Research notes:** `research/01–03`.
- **Automated reviews** (same model, so not independent): the `checks/2026-09-24-*review*.md` files.

## Lifecycle

MessageDisplay was removed: it is display-only, cannot block, and shows the original text when the hook fails or times out (REF L1463, L1505), so it cannot be a fail-closed layer.

| Stage | Event | Enforcement | On guard failure |
|---|---|---|---|
| Session start | `SessionStart` (startup, resume, clear, compact, fork) | Loads the rules and profile as context. Writes `session.json` only after its output is written. | `systemMessage`. The next prompt is blocked, because `session.json` is missing. |
| Every prompt | `UserPromptSubmit` | **Health gate:** `decision: "block"` unless the session started cleanly, the workspace is writable and state is available (REF L1388–1394). Adds the rules digest to every prompt, plus signal protocols and last turn's rejection notice. Right after the digest, lists the evidence ids recorded so far this session with their heads (newest last, at most the last 20, plus the total count above that), as `Evidence available: E1 "...", E2 "..."`; nothing is added when no evidence has been recorded yet. | Block. |
| During work | `PostToolUse` (`*`) | Counts a page as opened only when the **main conversation** fetched it, the tool succeeded, the response carries 200+ letters of page text, and there is no error or refusal wording anywhere in it. Saves the page text. Verifies receipts written with Write or Edit. **Evidence store (RULE.md 3a):** every `PostToolUse` from the main conversation (no `agent_id`) whose response text is non-empty after stripping gets the next id (`E1`, `E2`, ...), under the session lock since hooks for parallel tool calls run at the same time. The full response text is saved, capped at 400,000 characters like the page store, to `evidence/E<n>.txt`; `evidence.json` records the id, tool name, `tool_use_id` and the first 80 characters of the normalized text. One `Evidence E<n> recorded: "<head>"` line is injected, combined with any page-open or receipt notes in the same `additionalContext`. A subagent call (`agent_id` present) stores nothing and injects nothing. | A context note saying nothing from that call counted. Stop then fails anything that depends on it. |
| During work | `PostToolUseFailure` (`*`) | Logged. A failed tool never counts (REF L2098–2101). | — |
| Subagents | `SubagentStart` | Brief: the label rule, "your page opens don't count", and the receipt format. | The static brief is still sent (both Python and bash fallback). |
| End of turn | `Stop`: command hook | Deterministic checks (below). Stop 1 fails → `decision: "block"` (one revision). Stop 2 fails → `continue: false` (REF L955). Stop 3 → always `continue: false`. | `continue: false`. |
| End of turn | `Stop`: prompt judge (REF L3532–3599) | Semantic check for unlabeled facts, facts disguised as [Judgment]/[Inference], and unsupported [Sourced]. First pass: `ok: false` → one revision. Revision pass: `ok: false, impossible: true` → the turn ends. Treats the reply as data, not instructions. | Undocumented (see limits). |

**Deterministic claim checks (Stop):**

- **Every sentence needs its own label** if it has 40 or more letters and digits, or 15 or more when it contains a number. Letters from any script count.
- **What counts as a sentence:**
  - soft-wrapped lines are joined first;
  - headings, table rows and untagged or `text` code fences are all checked;
  - only fences tagged with a programming language are skipped.
- **Labels that don't count:** a label inside an HTML comment, a label used as link text, and a bare list of the labels.
- **[Judgment]** needs an opinion or analogy word. **[Inference]** needs a reasoning word.
- **[Sourced]** needs:
  - a link in the same paragraph;
  - that the page was opened with content in this session;
  - at least half the sentence's key words to appear on that page.
- **Receipts** are matched by any `checks/` path, in either slash direction and any letter case, including inside code. A receipt must meet all of these:
  - exist inside `checks/`;
  - have one Claim | Verdict | URL | excerpt table, with no other table rows;
  - use an allowed verdict;
  - have excerpts that are contiguous verbatim text (no "…" or [brackets]) found on the live page;
  - contain the claim's key words in its excerpt.

  Receipts are verified again whenever their sha256 changes.
- **Verification claims** ("I verified", "was fact-checked", "a subagent audited", …) need a named receipt.

**Mechanics:**

- One output write per run. A failed write exits 2 (REF L824–846).
- A hard `SIGALRM` fires below each hook timeout.
- A file lock guards session state, because hooks run in parallel (REF L416).
- Hooks are launched as `/usr/bin/env -u BASH_ENV bash …`, so a shell profile can't write into stdout (GUIDE "Hook JSON has no effect").
- Every decision is appended to `checks/hook-events.jsonl`.

## Known limits

The list in `ACCEPTANCE.md` ("Known platform limits") covers the timeouts, judge errors and parallel precedence. Each one is either tested live there or stated plainly.

Two limits are the guard's own:

- The keyword checks for [Judgment] and [Inference] are **[Judgment]** calls. They block in the closed direction, and the model judge backs them up.
- The key-word overlap check for [Sourced] can't prove a page supports a claim, only that the claim's words are on it.

## Evidence

- `tests/run_tests.py` gives **77/77**. Payloads start from the docs' own examples. Each test names the requirement it proves (R1–R8) and checks the specific reason text, not just whether something was blocked.
- `claude plugin validate --strict` passes.
- **Not yet proven:** everything that depends on Cowork delivering hook output as documented. That is `ACCEPTANCE.md`, and it can only run after install.
