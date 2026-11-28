# Root report: direct-source verification

## Scope and verdict

Read-only comparison completed on 2026-11-12. The original root report and all three assigned direct sources were read fully with numbered, bounded outputs, without truncation. Every document was below the 150,000-byte pause threshold. SHA-256 values measured before and after reading matched. These establish current identities, not historical identity: no historical baseline hashes were supplied. ˢʳᶜ

The code-verification skill and references/verification-matrix.md were read completely first. Specification verdict: partial documentary grounding. Runtime effectiveness and universal causal claims remain inconclusive. ⁱⁿᶠ Fix: preserve direct documentary findings and obtain separately authorized raw evidence for broader claims.

## Complete examined sources and hashes

Paths below are relative to `/Users/andre.richardson/Documents/jackson-richards/`. Each full file, including all tables, headings, examples and caveats, was read. Byte counts and hashes came from file bytes measured this turn and remained unchanged after reading. ˢʳᶜ

| Source | Bytes | Lines | SHA-256 |
| --- | ---: | ---: | --- |
| reports/Claude root fault report.md | 4,721 | 57 | dfa7d811a024abb4b65844eb8950c5d5fc112f2f47c2213af149d11116d7ca11 |
| hooks-build/SELF-AUDIT.md | 12,286 | 48 | 71001f13f6138bad337dfb0962cbe360f1e94c0c001e5efa30fd17bdcf14347f |
| HANDOFF.md | 16,826 | 179 | 4142a987afa299d1e3d06939a59aa4b7a56e104278766cb2bbc1030d46c875c1 |
| checks/2026-11-10-battery-workflow-adversarial-review.md | 18,147 | 107 | 8df841a8e7b99ccb24b2f5c89ef1a8d4a9d90c4fedaa48e9ef7f651966a3d297 |

## Material findings

### Outside-check conclusion omits its source's limits

Root report, “What has held,” describes “A check outside Claude that can refuse and that looks at a real thing” and says “No reviewer found a case of Claude getting past one.” This is an absence-of-observed-bypass statement; it does not itself say a complete containment boundary was proved. ˢʳᶜ

Its cited adversarial review, “Verdicts,” says: “Nothing has yet been shown, on this machine, to keep a test result out of reach of the agent being checked.” Under “Most serious failures, with evidence,” it describes writable checking controls, stale passes approving changed code, and negative approval words accepted. It also records narrow refusals: “wrong words, an old message, a changed file and a second approval were each refused.” Under “Repair or reuse,” it says: “No arrangement has been tried on this machine.” ˢʳᶜ

The narrow reported refusals do not establish general outside-check success, and no observed bypass does not establish containment. ⁱⁿᶠ Fix: carry forward each refusal's exact tested scope and timing, alongside the explicit unproven-isolation caveat.

HANDOFF, “Hook plugin: honest status,” distinguishes script decisions from harness delivery: “No live logged-in session has ever run these hooks.” It also records that the approach “leaks” and lists platform fail-open limits, including timeouts and MessageDisplay errors. These limits are omitted from the root report's successful-check category. ˢʳᶜ Fix: find separate live evidence for the specific unrun-command hook example before calling it demonstrated enforcement.

### Behavioral synthesis is supported by episodes, not established as universal

Root report, “The root,” says: “Claude swaps Jackson's goal for something nearby that it can finish and show.” Its opening says it covers “how Claude fails on any task.” SELF-AUDIT documents particular episodes consistent with this interpretation, including “Over-engineering as a reflex when criticized,” “Confused ‘thorough’ with ‘useful’,” and a rejected style tile with a check passing “9 of 9.” ˢʳᶜ

The original explicitly preserves the internal-cause caveat in “What is not established”: “Why Claude makes the swap. Claude cannot see inside itself.” It also says a fair count is unavailable because the record holds complaints only. It should therefore not be characterized as asserting an established psychological cause. ˢʳᶜ

The assigned sources establish what these documents report, not a universal root, frequency across all work, or access to internal causes through self-description. ⁱⁿᶠ Fix: label the behavioral synthesis as an interpretation and compare original requests against delivered outcomes; preserve the internal-cause and denominator caveats.

### Same-model checking criticism exceeds the quoted failure's scope

Root report, “What has never worked,” says “Claude checking Claude” and cites “graded myself with fixtures I wrote.” That quotation matches HANDOFF, “My failures in the Cowork session,” which also records “led with ‘73/73 passing’.” SELF-AUDIT's initial failure table similarly records invented fixtures and same-model reviews mislabeled independent, but expressly says those reviewers “catch bugs.” ˢʳᶜ

These support problems with author-controlled oracles and unsupported independence, not a finding that every same-model check fails. ⁱⁿᶠ Fix: narrow the conclusion to those observed defects and assess checker findings separately from execution evidence.

### Documentary runtime reports are not new runtime proof

The adversarial review's “Most serious failures, with evidence” distinguishes several evidence grades: fabricated `runPrompt`/`didRun` exit replies inferred possible from code, with no real case sought; real chat-log-folder writes untested; Copilot live availability untested; concurrency not stress-tested; and no hard-kill recovery test. Its “Skills and tools: used, failed, skipped” rejects “that agents were shown to fake results,” explaining that the finding concerns inability to detect faking. ˢʳᶜ

It also reports main-agent stale-pass and approval-word reproductions. This task read those reports but did not inspect raw probes or reproduce their outputs. ˢʳᶜ Fix: preserve separate labels for source inspection, documentary runtime reports, helper reports, and directly reproduced behavior in the overall self-audit.

## Accurate quotations and their boundaries

- Root report “The root” accurately quotes SELF-AUDIT's “Over-engineering as a reflex,” “Confused ‘thorough’ with ‘useful’,” and rejected “9 of 9” check, under the September “Second reply” and “Workflow 1” entries and October “Squire style tile, draft three.” ˢʳᶜ
- Root report's “73/73 passing” and “graded myself with fixtures I wrote” match HANDOFF's “My failures in the Cowork session.” That admission alone does not establish every outcome in the root report's accompanying table. ˢʳᶜ Fix: source the concrete non-working result separately when repeating the broader table claim.
- Root report's “no” approval example matches the adversarial review's “No counts as approval” finding, describing exact-text comparison in `his_message_gap` and the fixture message “no, do not approve this.” The raw fixture was outside scope. ˢʳᶜ

## Unexamined sources and unsupported breadth

No assigned document independently establishes the exhaustive reviewer assertions in the root report's opening, “What has never worked,” “What has held,” and “What is not established.” Reviewer artifacts were not examined. ˢʳᶜ Fix: read those artifacts before treating agreement or negative findings as exhaustive.

The friction/reflection records, complaint counts and categories, “37” target movements, minimal-loop-plan's Codex repair claim, current Anthropic wording, and separate proof for the unrun-command rejection example were not examined here. The underlying chat records, raw probe programs/results, hooks, approval code, logs and reviewer artifacts referenced by the assigned documents were not opened. ˢʳᶜ Fix: allocate those claims to separately authorized primary-source reads and leave them unverified in this report. Complaint counts require eligible successful and unsuccessful cases before a rate can be established.

No assigned file section was skipped or read shallowly. No archive was extracted and no broad additional-source or network work occurred. ˢʳᶜ

## Actions and report-only write

All shell calls used `/Users/andre.richardson/Documents/jackson-richards/Codex` with `login:false`. The verification used skill/reference reads, one narrow file-discovery command returning no matches, full numbered source reads, byte counts and SHA-256 calculations. No tests, native/service/model CLI, network, install, Git or configuration actions occurred. ˢʳᶜ

The parent subsequently authorized this report-only write. Before writing, the target was absent and its parent directory existed. The first write failed with a filesystem PermissionError; exact-path write permission was then granted, allowing this save. No source, test, configuration, notes or INDEX file was edited. ˢʳᶜ
