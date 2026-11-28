# Hooks conformance re-review: deep-learn-guard v0.2

Date: 2026-09-24. Reviewer: independent adversarial agent (second pass).
Ground truth: REF = `tmp/hooks.md` (3,853 lines), GUIDE = `tmp/hooks-guide.md` (1,064 lines). I opened every cited line with `sed -n`.
Under review: `hooks-build/deep-learn-guard/{hooks/hooks.json, scripts/run.sh, scripts/guard.py, rules/core.md, tests/run_tests.py}` and `hooks-build/DESIGN.md` (v0.2). Line numbers like `guard L415` point to `scripts/guard.py`.
Method: I copied the plugin to a VM temp folder (`/tmp/dlg`), ran the suite there, and ran 46 new adversarial cases (`/tmp/adv/adv.py`) plus a slow-trickle server test (`/tmp/adv/trickle.py`). All runs used their own `CLAUDE_PLUGIN_DATA` and a throwaway workspace. I changed no plugin files.

**Test suite:** `python3 tests/run_tests.py` gave **44/44 passed** in 42.2 s.

**Headline:** most v0.1 findings are fixed. Seven are only partly fixed. I found six new issues, and two of them are serious false passes:
- a prose paragraph that uses three different labels skips the link check entirely;
- a receipt that PostToolBatch never verified passes Stop, which happens when the receipt came from a bash write, an earlier session, or a fetch that ran past the timeout.

DESIGN.md says "every finding in it is fixed in v0.2". That sentence is not accurate yet.

## 1. Prior-audit findings: status

| Item | Verdict | Doc line(s) | Verbatim doc excerpt or evidence | Exact fix |
|---|---|---|---|---|
| SessionStart matcher missing `fork` | FIXED | REF L1138 | hooks.json L6 `"startup\|resume\|clear\|compact\|fork"`. Test "SessionStart matcher covers fork" passes. | none |
| PostToolBatch timeout loses page opens | FIXED | REF L869 "discarding the hook's output" | guard L433–437 writes `opened.txt` before any fetch. The test "Page opened in a slow batch is still recorded" passes. | none |
| PostToolBatch receipt fetch exceeds the timeout | PARTLY | REF L869 | The budget is checked only *between* rows (guard L393–398). `urlopen(timeout=8)` limits each socket wait, not the whole read. **Measured:** a server that sends 1 byte every 5 s kept one `page_text()` call busy for **60.1 s**. Two such URLs take more than 90 s, so the hook is canceled, `receipts.json` is never written, and Stop then passes the receipt (see new issue N2). | In `page_text`, read in chunks and enforce a wall-clock limit: `end=time.time()+timeout; chunks=[]; while time.time()<end: b=resp.read(65536); if not b: break; chunks.append(b)`. If time runs out, return `("error","slow page")`. Give `page_text` the batch deadline and cap it at `min(8, deadline-now)`. |
| Failed fetches count as opened | PARTLY | REF L2192 "The value is a serialized string or content-block array" | guard L415 checks only `isinstance(resp, str)` and the prefix `^(error\|failed\|<tool_use_error>)`. **Case 17:** `tool_response=[{"type":"text","text":"Error: 404"}]` still counts as opened. **Case 18:** `"Request failed with status code 404"` counts as opened. (That this is WebFetch's real error text is **[Unverified]**.) | Flatten list responses first: `if isinstance(resp, list): resp=" ".join(b.get("text","") for b in resp if isinstance(b, dict))`. Search the first 200 characters instead of matching a prefix: `TOOL_ERROR_RE = r"(?i)^\s*(error\|failed\|<tool_use_error>)\|\b(request failed\|status code [45]\d\d\|http [45]\d\d)\b"` with `.search(resp[:200])`. |
| Stop used `decision:"block"` | FIXED | REF L2622, L2633 | guard L618–621 emits `hookSpecificOutput{hookEventName:"Stop", additionalContext}`. Test "Stop feedback uses hookSpecificOutput.additionalContext" passes. | none |
| Static rules in SessionStart, not CLAUDE.md | FIXED (documented) | REF L1035 "For instructions that never change, prefer CLAUDE.md." | DESIGN §2 "Why a hook instead of CLAUDE.md" cites L1035. | none |
| run.sh comment "with a user warning" | FIXED | n/a | run.sh L20–21 now reads "Every other event exits 0 with no output." | none |
| Another Stop hook's `stop_hook_active` gives a false FAILED | FIXED, with a new edge (N3) | REF L2554 | guard L600–605 keys on its own `stop.json` `turn_id`. The test "Another hook's stop_hook_active doesn't consume our revision" passes. | See N3 (stale `turn.json`). |
| Second pass checks only the revision text | PARTLY | REF L2556 | guard L607 requires labels in the revision only when the first problem was about labels. **Case 32:** after a "[Sourced] with no link" problem, the revision `"[Inference] Relabeled claim 1."` passes. | Save the first-pass message in `stop.json` (`"msg": last_assistant_message[:20000]`). On the second pass, run `check_reply` on `saved_msg + "\n\n" + new_msg`, and drop only the problems whose snippet or URL the new message fixes by quoting it with a new label. The simpler version: require the revision to be at least 50% as long as the first message. |
| Phrasing: `SIGNAL_TEXT` "wait" and "box" were imperative | FIXED | REF L1037 | guard L277–283: "The deep-learn "wait" protocol covers this case: a simpler re-pitch ..." | none |
| `browser_batch` navigate, `open_url`, `preview_start` not recorded | FIXED | REF L2166 | guard L60, L420–424. Test "browser_batch navigate and open_url count as opened" passes. | none |
| `navigate` url `back`/`forward` logged | NOT FIXED (harmless) | n/a | guard L418–424 records any string. | `if not re.match(r"https?://", url): continue` |
| Prefix matching between parent and child URLs | FIXED | n/a | guard L181–183 uses exact normalized equality. Test "Site root does not validate a deep link" passes. | none |
| Receipt header variants | FIXED | n/a | guard L352–353. Test "Receipt with Source/Quote headers..." passes, and L568 flags a receipt with 0 rows. | See N5 for the `Doc line(s)` format. |
| Blank line after the separator drops rows | FIXED | n/a | guard L361–362. | none |
| Fabricated tail after an ellipsis | PARTLY | n/a | Pieces of 4 or more characters are now required (guard L348). Pieces under 4 characters are still dropped, and `[...]` inserts are deleted. **Case 33:** `"making a single request is ... not ... the same as the effect"` counts as found. **Case 34:** `"... is [not] the same ..."` counts as found. **Case 37:** `"effect ... server ... request ... identical"` counts as found (four common words). | In `excerpt_found`: (1) Fail when any piece is 1 to 3 characters long, instead of dropping it. (2) Fail when a bracket insert contains `\b(not\|no\|never\|n't\|un\w+)\b`. (3) Require each piece to have at least 3 words. (4) Require the pieces in page order: `pos=0; for p in pieces: i=pg.find(p,pos); if i<0: return False; pos=i+len(p)`. |
| Receipt path with a subfolder or a space | PARTLY | n/a | `RECEIPT_REF_RE` (guard L44) finds `sub/r.md`. It does not find `` `checks/my receipt.md` ``: probe output `['sub/r.md', '2026-09-24-x.md']`. | Add a backtick form: ``r"`[^`]*checks/([^`]+?\.md)`\|checks/([^\s)`'\"<>\|]+?\.md)\b"`` and merge both groups. |
| Missing `session_id` shares state | FIXED | n/a | guard L93–99 keys on `transcript_path` or the parent PID. Test "Session without an id has its own opened-pages list" passes. | none |
| Wikipedia parentheses | FIXED | n/a | guard L164–169. Test passes. Case 16 (a markdown link to a URL with parentheses) passes. | See N6 (percent-encoding). |
| Unicode punctuation attached to a URL | PARTLY | n/a | Em dash, en dash, `。`, `，` and `、` are excluded (guard L43). Curly quotes are not. **Case 13:** `“https://a.com/x”` is read as `https://a.com/x”`, a false block. | Add `“”‘’` to the `URL_RE` exclusion class, and add `”’` to the `clean_url` rstrip. |
| Label list or code triggers [Sourced] checks | FIXED, but overbroad (N1) | n/a | guard L497–499, L549. Test passes. | See N1. |
| Signal words match ordinary prompts | PARTLY | n/a | "check my calendar", "box-shadow" and "what is the status" are fixed. **Case 23:** `"Check: is my calendar free tomorrow?"` is read as the check signal. **Case 24:** `"why is my build failing? fix it"` is read as teaching, so a long unlabeled debug answer gets feedback. | `SIGNAL_RE = r"^\s*(?:(box\|check)\s*[.!?]*\s*$\|(wait)\s*([,.:;!?—]\|$))"`. This keeps "wait, ..." but makes "box" and "check" match only when sent alone. Add a task guard to `TEACH_RE`: `teaching = TEACH_RE.search(p) and not re.search(r"(?i)\b(fix\|run\|deploy\|rename\|install\|build it\|debug)\b", p)`. |
| An offer counted as a check claim | FIXED | n/a | guard L46–52. Test "Offer to check is not a check claim" passes. | See N4 for new misses. |
| `.probe` race | FIXED in code | REF L416 | guard L102–107 now uses `os.access`. Test "No stray .probe file left" passes. The old `jackson-richards/checks/.probe` (2 bytes, mtime 03:26) is still on disk. | Andre can delete `checks/.probe` by hand. I did not delete it. |

## 2. DESIGN.md v0.2 citation audit

| Item | Verdict | Doc line(s) | Verbatim doc excerpt or evidence | Exact fix |
|---|---|---|---|---|
| "added to Claude's context at the start of the conversation" | correct, verbatim | REF L1193 | "String added to Claude's context at the start of the conversation, before the first prompt." | none |
| "five matcher values are in REF L1133–1138" | off by one | REF L1134–1138 | L1133 is the table's separator row. The values `startup`...`fork` are on L1134–1138. | Change to "REF L1134–1138". |
| `compact` re-inject, GUIDE L315 | correct | GUIDE L315 | "Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction." | none |
| "String added to Claude's context alongside the submitted prompt" | correct, verbatim | REF L1385 | same text | none |
| 30 s default / discard, REF L1347–1349 | correct | REF L1347, L1349 | "`UserPromptSubmit` hooks have a default timeout of 30 seconds" / "its output, including any `additionalContext`, is discarded" | none |
| "once after every tool call in a batch has resolved" | correct, verbatim | REF L2162 | "Runs once after every tool call in a batch has resolved, before Claude Code sends the next request to the model." | none |
| `tool_calls[]` with `tool_name` and `tool_input`, REF L2166 | incomplete | REF L2166, L2177–2183 | L2166 names only `tool_calls`. The field names appear in the example on L2177–2183. | Change to "REF L2166, L2177–2183". |
| Timed-out output discarded, REF L869 | correct | REF L869 | "cancels a `command`, `http`, or `mcp_tool` hook that reaches its `timeout`, discarding the hook's output" | none |
| SubagentStart, REF L2384 | correct, verbatim | REF L2384 | "String added to the subagent's context at the start of its conversation" | none |
| Stop `additionalContext` "when the hook is working as designed and giving Claude guidance", REF L2633 | correct, verbatim | REF L2633 | same text, plus "the same loop protections as `decision: "block"`" and "no hook error notification is shown" | none |
| `last_assistant_message`, REF L2556 | correct | REF L2556 | "contains the text content of Claude's final response" | none |
| `stop_hook_active` true for any Stop hook, REF L2554 | correct | REF L2554 | "`true` when Claude Code is already continuing as a result of a stop hook" | none |
| `/goal`, REF L2549 | correct | REF L2549 | "a built-in shortcut for a session-scoped prompt-based Stop hook" | none |
| systemMessage "Warning message shown to the user", REF L958 | correct, verbatim | REF L958 | same text | none |
| REF L1037 quote with an ellipsis | correct, fair ellipsis | REF L1037 | "Write the text as factual statements rather than imperative system instructions." ... "Text framed as out-of-band system commands can trigger Claude's prompt-injection defenses" | none |
| PHR (c) "may now overtrigger" | correct | research/03 L117, L77 | "these models may now overtrigger. The fix is to dial back any aggressive language." | none |
| Output format, REF L939, L808 | correct | REF L939, L808 | "Your hook's stdout must contain only the JSON object." / "Exit 0 means success, and is the intended exit code when you print JSON" | none |
| Nesting, REF L951 | correct | REF L951 | "It requires a `hookEventName` field set to the event name." | none |
| Size, REF L941–945 | correct, one ambiguity | REF L941, L944, L945 | "replaces it with the file path and a preview of up to the first 2,000 characters" / "Claude Code doesn't ask Claude to read the file" | "Anything longer is saved to a file" reads as if the plugin does that. The plugin trims at 9,000 (guard L78–79). Reword: "The plugin trims at 9,000. Past 10,000, Claude Code itself would save the text to a file and pass only a 2,000-character preview (REF L941–945)." |
| Exec form, REF L632 | correct, verbatim | REF L632 | "Prefer exec form for any hook that references a path placeholder." | none |
| +x marked [Inference], PLG U4 | correct | research/02 L226 | "No doc says whether Cowork's upload or sync keeps Unix `+x` permissions" | none |
| "leaves the gate silently disabled", REF L861 | correct, verbatim | REF L861 | "a mistyped path in `settings.json` leaves the gate silently disabled." | none |
| PLG §1.4 quote | correct | research/02 L107 | "`${CLAUDE_PLUGIN_ROOT}` changes when the plugin updates ... don't write state there." | none |
| PLG §2, Cowork doesn't read `~/.claude` | correct | research/02 L142 | "doesn't read the Claude Code CLI's `~/.claude` directory on your machine" | none |
| REF L1035 | correct, verbatim | REF L1035 | "For instructions that never change, prefer CLAUDE.md." | none |
| PLG U2, U5, U6 | correct | research/02 L224, L227, L228 | Each is listed as an unknown. | none |
| "every finding in it is fixed in v0.2" | inaccurate | this receipt §1 | Seven items are PARTLY fixed. | Change to "most findings are fixed. The re-review (checks/...-v2.md) lists the rest." |
| "`claude plugin validate . --strict` passed" | [Unverified] by me | n/a | I did not run the CLI in this VM. | none (label it as the builder's own run) |
| "44/44 passing" | confirmed | n/a | 44/44 in 42.2 s. | none |
| "Blocked sites ... marked 'could not auto-verify'" | true only toward Claude | guard L467–470 | The unverifiable rows appear only in the PostToolBatch context. Andre never sees them, and Stop ignores them. | See N2 fix (c). |

## 3. Stop output and the one-revision logic

| Item | Verdict | Doc line(s) | Verbatim doc excerpt or evidence | Exact fix |
|---|---|---|---|---|
| Stop `hookSpecificOutput.additionalContext` continues the conversation | confirmed | REF L2622, L2633, L2635–2642, L1022, L1047 | L2622: "Non-error feedback for Claude. The conversation continues so Claude can act on it". L1022: "The conversation continues so Claude can act on the feedback." L2635–2642 is the example with `"hookEventName": "Stop"`. | none |
| Never two feedback injections for one turn | holds, if `turn.json` is current | guard L602–616 | `stop.json` is saved *before* the emit (L616). Every later Stop with the same `turn_id` counts as a second pass and emits only a `systemMessage`. Case 31 (a third and fourth Stop in the same turn): both were FAILED, with no feedback. | none |
| Cannot loop | holds | REF L2554 "ends the turn after 8 consecutive blocks" | A second pass never continues the conversation, and a first pass continues it at most once per turn. The fallback without a turn record (L605) continues only when `stop_hook_active` is false (cases 28 and 29). | none |
| N3: a stale `turn.json` gives a false FAILED with no revision | bug (new) | REF L755 "`prompt_id` ... UUID identifying the user prompt currently being processed" (a common input field, so it is on Stop too) | **Case 30:** turn T1 got feedback. The next prompt's UserPromptSubmit did not run (timeout or crash), so `turn.json` still says T1. The first Stop of turn T2 was then reported as "FAILED CHECK (after one revision)", and the `teaching` flag came from the wrong turn. | In `on_stop`: `turn_id = inp.get("prompt_id") or turn.get("turn_id")`. If `inp.get("prompt_id")` is present and differs from `turn.get("turn_id")`, set `turn = {}` (the turn record is stale). |
| Repeated FAILED for one turn | minor | case 31 | When another hook keeps continuing (for example `/goal`), each later Stop shows FAILED again and appends to `hook-failures.log` again, which inflates the SessionStart failure summary. | Save `"failed": true` in `stop.json` on the first FAILED, and return early if it is already set. |
| "after one revision" wording when none happened | minor | guard L614, L605 | In the fallback path (no turn record, and `stop_hook_active` set by another hook), no revision was asked for. | Use "FAILED CHECK:" and add " (after one revision)" only when `stop_state.get("turn_id") == turn_id` and `turn_id` is set. |

## 4. New issues found (N1–N6)

| Item | Verdict | Doc line(s) | Verbatim doc excerpt or evidence | Exact fix |
|---|---|---|---|---|
| N1: three labels in one paragraph skip the link check | false pass (serious) | guard L549 | **Case 9:** `"[Sourced] Retries are safe. [Inference] So queues can resend. [Judgment] Use keys."` with no link passes. Normal teaching prose often mixes labels this way. | Skip a unit only when it is a list of the labels themselves. Add `LABEL_LIST_RE = re.compile(r"\[\s*(Sourced\|Inference\|Judgment\|Unverified)\s*\](\s*(,\|/\|or\|and\|, or\|, and)\s*\[\s*(Sourced\|Inference\|Judgment\|Unverified)\s*\]){2,}", re.I)`, remove its matches from the unit, and check whatever [Sourced] remains. |
| N2: a receipt never verified this session passes Stop | false pass (serious) | guard L451–453, L562–576 | The verifier runs only for `Write` and `Edit`. **Case 42:** a receipt written with `mcp__workspace__bash` (`cat > checks/x.md`) passes. **Case 46:** a receipt from an earlier session (not in `receipts.json`) passes. Timeout cancellation (§1) leads to the same result. **Case 39:** excerpts under 20 characters count as "unverifiable" and pass. **Case 38:** a pipe inside an excerpt splits the cell, the excerpt becomes 11 characters, and the row passes. **Case 41:** row 11 and later are never checked, and they pass. | (a) At Stop, when a named receipt exists but `receipts.get(name)` is None, run `verify_receipt(read_text(path), time.time()+15)` right there, inside the 30 s Stop timeout. (b) In PostToolBatch, also verify any `checks/*.md` whose name appears in a call's `json.dumps(tool_input)` and whose mtime is newer than the batch start minus 120 s. (c) Treat the unverifiable reason "excerpt under 20 characters", and every row after 10, as problems (code `receipt-unchecked-rows`). Show the other unverifiable rows to Andre as a non-blocking `systemMessage`. (d) Split cells with `re.split(r"(?<!\\)\|", ...)`. When a row has more cells than the header, join the extra cells back into the excerpt cell. |
| N3: stale `turn.json` | bug | REF L755 | see §3 | see §3 |
| N4: check-claim phrasings missed | false pass | guard L46–52 | **Case 19:** "All claims were independently verified." passes. **Case 20:** "This was reviewed by an independent agent." passes. | Add these alternatives: `\|independently (checked\|verified\|audited\|reviewed\|re-?checked)` and `\|(reviewed\|checked\|verified\|audited) by (a\|an\|the) (separate\|independent\|second\|checker)`. |
| N5: the check-claims receipt format for docs (`Doc line(s) \| Verbatim doc excerpt`) is flagged as a format error | false block | guard L352, L568–571 | **Case 45:** a reply naming such a receipt gets the feedback "has no table with URL and excerpt columns". This receipt uses that format, so a reply citing it will be sent back. **Case 43:** the same message appears when a row's URL cell has no URL, which is misleading. | In `parse_receipt`, when a header has an excerpt column and a `doc line`/`line(s)`/`location` column but no URL column, return a marker `{"local": True}`. `on_tool_batch` then stores `rows=-1`, and Stop skips the format problem for it. Count rows whose URL cell has no URL as `missing` with the reason "no URL", instead of dropping them. |
| N6: URL normalization edges | false block and false pass (minor) | guard L172–178 | **Case 7:** a nested child bullet with the link (`- [Sourced] claim\n  - source: URL`) is a false block, because an indented bullet starts a new unit (L502). **Case 14:** `_URL_` in italics is a false block. **Case 15:** `%28b%29` vs `(b)` is a false block. **Case 1:** the page was opened with `?utm_source=x` and cited without it, a false block. **Case 5:** the path's case is lowered, so `/wiki/IDEMPOTENCE` matches `/wiki/Idempotence`, a false pass (Wikipedia paths are case-sensitive after the first letter). | Start a new unit only for top-level items: `ITEM_RE = re.compile(r"([-*+]\|\d+[.)])\s")` with no leading `\s*`, so indented children stay with their parent. In `clean_url`, rstrip `_` when the match was preceded by `_`. In `norm_url`: apply `urllib.parse.unquote`, drop `utm_*`, `fbclid` and `gclid` query parameters, and lowercase only the host (`host, _, path = url.partition("/"); return host.lower() + ("/" + path if path else "")`). |

## 5. Phrasing of injected strings (REF L1037)

REF L1037: "Write the text as factual statements rather than imperative system instructions."

| Item | Verdict | Doc line(s) | Verbatim doc excerpt or evidence | Exact fix |
|---|---|---|---|---|
| rules/core.md (six paragraphs) | conforms | REF L1037 | "Andre's learning workspace uses the deep-learn skill ... because it holds his tested teaching rules." Every paragraph is written as fact plus reason. | none |
| `SIGNAL_TEXT` wait, box, check (guard L277–287) | conforms | REF L1037 | "The deep-learn "wait" protocol covers this case: a simpler re-pitch ..." | none |
| `TEACH_TEXT` (L288–290) | conforms | REF L1037 | "This prompt is a teaching request, so the deep-learn skill and the four claim labels apply to the reply." | none |
| PROFILE-missing line (L267–268), `failure_summary` (L228–232) | conforms | REF L1037 | "These are the areas where replies in this workspace have most often slipped." | none |
| PostToolBatch notes (L443–473) | conforms | REF L1037 | "Only pages opened in this session count as sources for [Sourced] claims." "Those rows need a corrected excerpt..." is normative, but it is stated as a fact. | none |
| `SUBAGENT_TEXT` (L483–488) | conforms | REF L1037 | "A script compares quoted excerpts against the live pages, so excerpts are copied verbatim..." | none |
| Stop problem lines and header (L543–621) | conforms | REF L1037 | "Opening it now or relabeling the claim [Unverified] resolves this." / "One revision is allowed, and the revision restates the corrected content in full." | Optional: the header promises "restates the corrected content in full", and the code does not enforce it (see §1, second pass). Enforce it or drop the phrase. |
| "FAILED CHECK" / "UNCHECKED" all-caps | conforms (documented exception) | research/03 L117 (PHR (c)) | DESIGN §2 says these are user-facing labels, not emphasis. | none |
| run.sh fallback context (run.sh L24) | conforms | REF L1037 | "The deep-learn-guard hooks are inactive in this session because python3 is not available to them" | none |

## What I tried to break

46 cases in `/tmp/adv/adv.py` (Stop verdict after a real PostToolBatch and UserPromptSubmit sequence, plus unit probes of `classify_prompt` and `excerpt_found`), the slow-trickle timing test, and 5 regex probes.

**False passes (cheating that slips through):**
- Three-label prose paragraph (N1, case 9).
- A receipt written with bash, or from an earlier session (cases 42 and 46).
- Excerpts under 20 characters (case 39).
- A pipe inside an excerpt (case 38).
- Row 11 or later (case 41).
- `[Sourced: MDN]` form (case 10). `LABEL_RE` needs `\]` right after the word, so this is not seen as a label. Fix: `LABEL_RE = r"\[\s*(Sourced|Inference|Judgment|Unverified)\b[^\]\n]{0,60}\]"`, with the same change to `SOURCED_RE`.
- `(Sourced)` in parentheses (case 12, minor).
- Failed fetch given as a content-block array, and "Request failed ..." (cases 17 and 18).
- "independently verified" and "reviewed by an independent agent" (cases 19 and 20).
- Negation or bracket insert in an excerpt, and a word-salad ellipsis (cases 33, 34 and 37).
- A labeled one-line revision (case 32).
- Path-case collapse (case 5).
- A trickle server that outlasts the hook timeout (60.1 s for one URL).

**False blocks:**
- Nested child bullet carrying the link (case 7).
- Curly quotes around a URL (case 13).
- `_url_` (case 14).
- Percent-encoded parentheses (case 15).
- A tracking query string (case 1).
- The `Doc line(s)` receipt format (case 45).
- "Check: is my calendar free tomorrow?" read as the check signal (case 23).
- "why is my build failing? fix it" read as teaching (case 24).
- Stale `turn.json`, giving FAILED with no revision (case 30).

**Held up:**
- `http` vs `https` (case 3) and an uppercase host (case 4).
- `?id=1` vs `?id=2` blocked (case 2).
- `[Sourced]` in a blockquote with no link, blocked (case 6).
- A list continuation line without a bullet (case 8).
- Lowercase `[sourced]` (case 11).
- A markdown link to a URL with parentheses (case 16).
- "Wait!!", "  WAIT", "box" and "checking in" (cases 21, 22, 25 and 26).
- No UserPromptSubmit record at all, then a second stop (cases 28 and 29).
- Four Stops in one turn with no second feedback (case 31).
- Curly-quote excerpt vs straight page text, and `&rsquo;` on the page (cases 35 and 44).
- A markdown-link URL cell with a fabricated row 2, caught (case 40).
- `checks/sub/r.md` found.
- A trailing `).` stripped.

`"wait — I meant the other file, rename it"` is read as the wait signal (case 27). That is ambiguous, and I left it as is.
