# Hooks conformance review: deep-learn-guard

Date: 2026-09-24. Reviewer: independent adversarial agent.
Ground truth: `code.claude.com/docs/en/hooks.md` (REF, local copy, 3,853 lines) and `code.claude.com/docs/en/hooks-guide.md` (GUIDE, 1,064 lines), both read line by line with `sed -n` / `grep -n`.
Under review: `hooks-build/deep-learn-guard/{hooks/hooks.json, .claude-plugin/plugin.json, scripts/run.sh, scripts/guard.py, rules/core.md}` and `hooks-build/DESIGN.md`.
Test suite: `python3 tests/run_tests.py` gave **24/24 passed**. Adversarial harness: 45 Stop/PostToolBatch cases plus direct unit probes of `parse_receipt`, `excerpt_found` and `url_was_opened`, and a slow-server timing test. All of it ran in a VM temp directory with `CLAUDE_PLUGIN_DATA` and `cwd` pointed at a throwaway workspace.

## A. Config and output conformance

| Item | Verdict | Doc line(s) | Verbatim doc excerpt | Exact fix |
|---|---|---|---|---|
| hooks.json wrapper (`description` + `hooks`) | conforms | REF L659 | "Define plugin hooks in `hooks/hooks.json` with an optional top-level `description` field." | none |
| Event names (SessionStart, UserPromptSubmit, PostToolBatch, SubagentStart, Stop) | conforms | REF L2160, L2359, L2542, L1341, L1124 | section headings `### PostToolBatch`, `### SubagentStart`, ... | none |
| SessionStart matcher `startup\|resume\|clear\|compact` | deviates | REF L310, L1138 | "`fork` \| A new session forked from an existing one: `--fork-session` with `--resume` or `--continue`, the `/fork` background copy, or `/branch`" | Forked sessions get no rules or profile. Use `"matcher": "startup\|resume\|clear\|compact\|fork"`, or drop the matcher (REF L291: "`"*"`, `""`, or omitted \| Match all"). |
| No matcher on UserPromptSubmit / PostToolBatch / Stop | conforms | REF L327 | "`UserPromptSubmit`, `PostToolBatch`, `Stop`, ... \| no matcher support" | none |
| No matcher on SubagentStart (fires for every agent type) | conforms | REF L314, L2361 | "Supports matchers to filter by agent type name." | none needed. Optional: the brief goes to every subagent, including Explore and Plan. |
| Handler type `command` on all five events | conforms | REF L1128, L3530 | "Only `type: \"command\"` and `type: \"mcp_tool\"` hooks are supported." (SessionStart) | none |
| Exec form `command:"bash"`, `args:["${CLAUDE_PLUGIN_ROOT}/scripts/run.sh", ...]` | conforms | REF L470, L632 | "path placeholders like `${CLAUDE_PLUGIN_ROOT}` are substituted into `command` and into each `args` element as plain strings" | none |
| `timeout` in seconds | conforms | REF L430 | "Seconds before canceling." | none |
| PostToolBatch `timeout: 60` vs receipt verifier budget | bug | REF L869 | "Claude Code cancels a `command`, `http`, or `mcp_tool` hook that reaches its `timeout`, discarding the hook's output" | Measured: 2 receipts x 10 rows against a non-responding server took **96.2 s**. That run would be canceled. Also, `opened.txt` is appended only after the receipt loop, so the WebFetch URLs from that batch are lost, which later causes false "not opened" blocks. Fix: (1) write `new_urls` to `opened.txt` before any receipt verification. (2) Use one global deadline across all receipts in the batch (for example 40 s), and pass `timeout=min(8, remaining)` to `urlopen`. (3) Or set `"timeout": 120`. |
| additionalContext nesting (`hookSpecificOutput.hookEventName`) | conforms | REF L949–951, L1006 | "`hookSpecificOutput` ... requires a `hookEventName` field set to the event name." | none |
| SubagentStart supports additionalContext | conforms | REF L2384 | "String added to the subagent's context at the start of its conversation, before its first prompt." | none |
| PostToolBatch input `tool_calls[].tool_name / tool_input` | conforms | REF L2166, L2177–2183 | "PostToolBatch hooks receive `tool_calls`, an array describing every tool call in the batch" | none |
| PostToolBatch treats every fetch as "opened", even failed ones | bug | REF L2192 | "`tool_response` contains the same content the model receives in the corresponding `tool_result` block." | A 404, a blocked page or an error still counts as a source (false pass). Fix: skip the call when `tool_response` looks like an error, for example when it matches `(?i)^(error\|failed\|http 4\d\d\|http 5\d\d)` or contains an `is_error` marker. |
| Stop input `stop_hook_active`, `last_assistant_message` | conforms | REF L2554, L2556 | "Stop hooks receive `stop_hook_active`, `last_assistant_message`, `background_tasks`, and `session_crons`." | none |
| Stop `decision:"block"` + `reason` | conforms (doc prefers another channel) | REF L2620–2621, L2633 | "Use `additionalContext` when the hook is working as designed and giving Claude guidance ... the transcript labels it `Stop hook feedback` and no hook error notification is shown" | `decision:"block"` shows as a hook error. For a check that is working as designed, the doc points to `{"hookSpecificOutput":{"hookEventName":"Stop","additionalContext": "<numbered issues>"}}`. That has the same `stop_hook_active` and 8-cap loop protection (L2633). |
| systemMessage on Stop | conforms | REF L958, L949 | "Warning message shown to the user." Stop's section has no discard note, and I found none. | none |
| stdout only one JSON object; exit 0 | conforms | REF L939, L808 | "Your hook's stdout must contain only the JSON object." / "Exit 0 means success, and is the intended exit code when you print JSON" | none |
| 10,000-char cap handling | conforms | REF L941 | "`additionalContext`, `systemMessage`, and `initialUserMessage` strings, and its plain stdout, are capped at 10,000 characters" | none (additionalContext is trimmed to 9,000, systemMessage to 1,500; `reason` is not in the capped list) |
| Static rules injected via SessionStart instead of CLAUDE.md | deviates (soft) | REF L1035 | "For instructions that never change, prefer CLAUDE.md." | Accept this as a Cowork workaround, but say so in DESIGN §2 and cite L1035. |
| run.sh comment "Every other event: exit 0 with a user warning" | bug (comment vs code) | REF L958 | n/a | Only session-start prints a warning. Either remove "with a user warning" from the comment, or print `{"systemMessage":"deep-learn-guard is inactive: python3 is not available to hooks on this machine."}` for `stop` as well. |
| Loop: at most one block per stop-chain | conforms, with a false-FAILED path | REF L2554 | "The `stop_hook_active` field is `true` when Claude Code is already continuing as a result of a stop hook." | The flag is set by **any** Stop hook, for example `/goal` (L2549) or another plugin. If another hook blocks first, this hook never gets its one revision, and it reports "FAILED CHECK (after one revision)" even though it never asked for one. Fix: record `blocked_prompt_id` in `turn.json` when blocking, and treat the call as a second pass only if `stop_hook_active` is true **and** `turn.json` shows this hook blocked for the current `prompt_id`. Otherwise block once. |
| Second pass checks only the revision text | bug (Inference) | REF L2556 | "The `last_assistant_message` field contains the text content of Claude's final response" | If the revision message is short ("Relabeled claim 2"), the original flawed reply is never rechecked, and the turn passes. Fix: in the second pass, check the union of the first-pass message (save it to `turn.json` when blocking) and the new one. At minimum, require the new message to repeat the fixed claims. |

## B. DESIGN.md citation audit (every REF Lxxxx)

| DESIGN line | Cited | Verdict | Correct line(s) | Verbatim doc excerpt | Exact fix |
|---|---|---|---|---|---|
| L17 | REF L1193 | conforms | 1193 | "String added to Claude's context at the start of the conversation, before the first prompt." | none |
| L17 | REF L1135 (compact) | mis-cited | 1137; GUIDE L313–315 | "`compact` \| Auto or manual compaction" / GUIDE: "Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction." | Change to "REF L1137; hooks guide L315". |
| L18 | REF L1385 | conforms | 1385 | "String added to Claude's context alongside the submitted prompt." | none |
| L18 | REF L1347–1349 | conforms | 1347, 1349 | "a `UserPromptSubmit` command, HTTP, or MCP tool hook that reaches its timeout is canceled and its output, including any `additionalContext`, is discarded" | none |
| L19 | REF L2162 | conforms, verbatim | 2162 | "Runs once after every tool call in a batch has resolved" ... "the right place to inject context that depends on the set of tools that ran" | none |
| L20 | REF L2384 | conforms, verbatim | 2384 | "String added to the subagent's context at the start of its conversation" | none |
| L21 | REF L2618–2620 | mis-cited | 2620–2621 | "`\"block\"` prevents Claude from stopping" (2620); "Tells Claude why it should continue" (2621) | Change to "REF L2620–2621". |
| L21 | REF L2556 | conforms | 2556 | "use this field rather than reading `transcript_path`" | none |
| L22 | REF L2554 | conforms, verbatim | 2554 | "is `true` when Claude Code is already continuing as a result of a stop hook ... after 8 consecutive blocks." | none |
| L22 | REF L960 (systemMessage) | mis-cited | 958 | "Warning message shown to the user." | Change to "REF L958". |
| L27 | REF L1037 | conforms (ellipsis is fair) | 1037 | "Write the text as factual statements rather than imperative system instructions." | none |
| L30 | REF L931–966, L1004–1012 | conforms (loose) | 931–966; 1006–1015 | "Return `additionalContext` inside `hookSpecificOutput` alongside the event name:" (1006); the example ends at 1015 | Tighten to "REF L939, L808, L1006–1015". |
| L31 | REF L941–945 | paraphrase overstated | 941–945, 1027 | "replaces it with the file path and a preview of up to the first 2,000 characters" / L1027 "Claude can read the file, but Claude Code doesn't ask it to." | Replace "Claude only sees a 2,000-character preview" with "Claude gets a file path and a 2,000-character preview, and is not asked to read the file (REF L944, L1027)". |
| L32 | REF L640 ("Prefer…") | mis-cited | 632 | "Prefer exec form for any hook that references a path placeholder." | Change to "REF L632". |
| L32 | PLG U4 (+x) | stated as fact, source says inference | research/02 L114, L226 | "(this is an inference from [HK] exec-form semantics, not a documented guarantee)" | Add "[Inference]" to "It also doesn't depend on the +x bit". |
| L33 | REF L865 | mis-cited | 861 | "a mistyped path in `settings.json` leaves the gate silently disabled." | Change to "REF L861". |
| L34 | PLG 1.x | vague | research/02 L107 (§1.4) | "don't write state there." | Change to "PLG §1.4". |
| L42 | REF L2556 | paraphrase goes beyond the source | 2556 | "contains the text content of Claude's final response" | The doc does not say "not text written between tool calls". Mark that half [Inference]. |
| L29 vs build | own rule "No capitals" | self-contradiction | PHR (c) | "dial back any aggressive language" | "FAILED CHECK" and "UNCHECKED" are all-caps and reach Claude in the Stop `reason` and core.md. Either document this as a deliberate exception (a user-facing marker), or use "Failed check" in the text sent to Claude. |

## C. Phrasing (REF L1037: "factual statements rather than imperative system instructions")

| String | Verdict | Doc line | Excerpt | Exact fix |
|---|---|---|---|---|
| rules/core.md (all six paragraphs) | conforms | 1037 | "reads as project information" | none |
| `SIGNAL_TEXT["wait"]`: "...applies: re-pitch it in simpler words ..., retell the problem it solves, and ask one check question." | deviates (imperative list) | 1037 | "factual statements rather than imperative system instructions" | "...The deep-learn \"wait\" protocol covers this case: a simpler re-pitch with the missing context, a retelling of the problem it solves, and one check question." |
| `SIGNAL_TEXT["box"]`: "...applies: name the easy default, pull from at least three sources, and show which part came from where." | deviates (imperative list) | 1037 | same | "...The \"box\" protocol covers this: the easy default named, at least three sources, and each part traced to its source." |
| `SIGNAL_TEXT["check"]`, `TEACH_TEXT`, `SUBAGENT_TEXT`, PostToolBatch notes, Stop problem lines, run.sh fallback | conforms | 1037 | same | none |

## D. Tool-name regex `(web_?fetch|navigate)$` (re.I)

| Tool | Matched? | Correct? | Fix |
|---|---|---|---|
| `WebFetch` (Claude Code) | yes | yes | none |
| `mcp__workspace__web_fetch` (Cowork) | yes | yes | none |
| `mcp__Claude_Browser__navigate` | yes | yes | none. `url:"back"/"forward"` also gets logged, which is harmless noise. Skip those values. |
| `mcp__claude-in-chrome__navigate` | yes (tested) | yes | none |
| `WebSearch` | no | yes (must not count) | none |
| `mcp__Claude_Browser__browser_batch` with a `navigate` action | **no** (false block, case 24) | bug | Also walk `tool_input.actions[]`, and record `a["input"]["url"]` when `a["name"]` matches `navigate`. |
| `mcp__Claude_Browser__preview_start` (`url`) | no | bug | Add `preview_start` to the regex. |
| `mcp__Control_Chrome__open_url` (`url`) | **no** (false block, case 25) | bug | Use the regex `(web_?fetch\|navigate\|open_url\|preview_start)$`. |
| `mcp__claude-in-chrome__browser_batch` | no | bug | Same walk as `Claude_Browser__browser_batch`. |

## What I tried to break

Results of `tmp/adv/adv.py` (Stop verdict after a UserPromptSubmit + PostToolBatch sequence) and `adv2.py` (unit probes):

**False passes (a claim or receipt gets through when it should not):**
1. **Parent/child prefix match.** With `https://example.com` opened, a citation of `https://example.com/anything/at/all` passes (case 8). With `https://docs.python.org/3` opened, `.../3/library/os.html` passes (case 9). The reverse also passes: with `en.wikipedia.org/wiki/X` opened, a bare `https://en.wikipedia.org` citation passes. Opening one root page validates every deep link on that site. Fix: in `url_was_opened`, drop both `startswith` branches, or allow only a single trailing segment that matches `^v?\d+(\.\d+)*$|^index(\.html)?$`.
2. **Receipt header variants are silently skipped.** Headers `Source`, `Link`, `URLs`, `Quote`, and this receipt's own `Doc line(s) | Verbatim doc excerpt` all parse as 0 rows. PostToolBatch then only notes a "format" issue, `receipts[name].missing` is empty, and **Stop passes**. Fix: accept header names matching `(?i)^(source )?(url|urls|link|source)$` for URL and `(?i)excerpt|quote` for excerpt. In `stop_problems`, add a problem when a referenced receipt parsed to 0 rows.
3. **A blank line between the header separator and the rows** resets `header`, so every row is dropped and the receipt passes. Fix: reset `header` only when the next non-blank line is not a table line.
4. **Fabricated short tail after an ellipsis.** `excerpt_found("quick brown fox jumps ... not true", page)` returns True, because pieces under 12 characters are ignored. Fix: fail when any dropped piece of 4 or more characters is not on the page, or require every piece of 4 or more characters.
5. **Failed fetches count as opened.** `tool_response` is never inspected (see table A).
6. **Receipt paths the regex does not see.** `checks/sub/r.md` and `` `checks/my receipt.md` `` are never checked for existence (cases 36 and 38). Fix: `RECEIPT_REF_RE = r"checks/([^\s`'\")\]]+\.md)"`, and check `os.path.join(ws, "checks", name)` with subpaths allowed.
7. **Missing `session_id`.** Every session shares `sessions/no-session/opened.txt`, so a page opened in any earlier session counts. Fix: when `session_id` is absent, fall back to `transcript_path` or skip the Stop check.

**False blocks (a good reply gets sent back):**
1. **Wikipedia-style URLs with parentheses.** `https://en.wikipedia.org/wiki/Idempotence_(computer_science)` is cut at `(computer_science`, and the reply is blocked even though that exact page was opened (case 4). Fix: allow `)` in `URL_RE`, then strip one trailing `)` only when the URL's parentheses are unbalanced.
2. **Unicode punctuation attached to a URL** (`—`, `。`) becomes part of the URL (cases 32 and 33). Fix: add `—–。”’` to the character class `URL_RE` excludes, and to `norm_url`'s rstrip.
3. **A reply that talks about the labels** ("The four labels are [Sourced], [Inference], ...") is blocked for a [Sourced] with no link (case 40). The same happens when `[Sourced]` appears only inside a code fence (case 23). Fix: remove fenced and inline code before scanning, and skip units where 3 or more distinct labels appear together.
4. **Prompt signal words match ordinary requests.** "check my calendar" is read as the *check* signal, which injects "he wants the last answer audited" and then blocks a long unlabeled calendar answer as an unlabeled teaching reply (case 41). "box-shadow vs outline?" is read as *box* (case 42). "what is the status of my build? fix it" is read as a teaching request (case 44). Fix: `SIGNAL_RE = r"^\s*(/check-claims|wait|box|check)\s*[.!?]?\s*$"` (the signal word alone), and drop `what is|how do|...` from `TEACH_RE`, or require no imperative task verb.
5. **An offer is treated as a claim.** "Next I can run an independent check if you want." is blocked as "says an independent check ran" (case 43). Fix: require past tense, for example `independent(ly)? (check|audit) (ran|was run|found|confirmed)|an independent agent (checked|verified|reviewed)`.
6. **Timeout loss of opened pages** (see table A, measured 96.2 s against a 60 s timeout).
7. **Another Stop hook sets `stop_hook_active` first**, and a false FAILED CHECK follows (see table A).

**Held up correctly:** a trailing slash (case 1), a `#anchor` (2), a markdown link's href (3), `http` vs `https` plus `www` (11), `<autolink>` (31), a trailing `)` outside the URL (30), `.md` suffix normalization (34), two [Sourced] in one table row with one link (5, passes as designed), a fake URL shown as link text over a real href (7, blocked, correctly), lowercase and bold labels (14, 15), `stop_hook_active` giving a systemMessage and never a block (20), a missing `last_assistant_message` (18, no crash, no output), a 1.3 MB message (19, no crash), invalid stdin (suite), and WebSearch not counting as a page open (28).

**Side observation:** `jackson-richards/checks/.probe` (2 bytes, "ok", mtime 03:26) exists in the real workspace. `writable_dir()` writes and removes a fixed-name `.probe`. When hooks run in parallel (REF L416: "All matching hooks run in parallel"), one process's `os.remove` can fail, or a probe can be left behind. Fix: `tempfile.NamedTemporaryFile(dir=path, delete=True)` or `os.access(path, os.W_OK)`. I did not delete the file.
