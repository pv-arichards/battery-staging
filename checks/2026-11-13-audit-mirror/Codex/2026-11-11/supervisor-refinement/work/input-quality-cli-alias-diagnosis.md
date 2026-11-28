# CLI alias warning — bounded source diagnosis

The warning matches an official Codex startup failure branch that continues after helper-alias preparation returns an I/O error. The exact failed filesystem operation is still unknown; the warning alone does not name it. No CLI relaunch, repair or review was attempted during this diagnosis. ˢʳᶜ Source: official tagged `arg0` functions below; prior preflight opening; actual diagnosis tool activity.

## Observed failure and installed path

Previous informational command, reopened from `work/input-quality-route-preflight.md` and originally observed in this same worker:

```text
Command: codex --version
Exit code: 0
WARNING: proceeding, even though we could not create PATH aliases: Operation not permitted (os error 1)
codex-cli 0.167.1
```

The version label succeeded while alias setup reported failure. No review request/result exists from that command. This does not establish general CLI unusability or write-free startup. ˢʳᶜ Source: original command result and reopened preflight, `Exact local observations`.

New read-only metadata commands were `ls -ld`, `file` and `readlink` on the executable link and its standalone-current link. Results: ˢʳᶜ Source: actual command outputs.

| Item | Observed metadata |
|---|---|
| `/Users/andre.richardson/.local/bin/codex` | Symlink to `/Users/andre.richardson/.codex/packages/standalone/current/bin/codex` |
| `/Users/andre.richardson/.codex/packages/standalone/current` | Symlink to `/Users/andre.richardson/.codex/packages/standalone/releases/0.167.1-aarch64-apple-darwin` |
| Executable target | `Mach-O 64-bit executable arm64`; regular executable, 271011440 bytes |

It is a binary, so no text wrapper was opened or executed. Path/version agreement does not authenticate a release artifact or prove which source commit built this installed binary. No executable checksum, signature or build-provenance comparison was performed. ˢʳᶜ Source: `file`/link metadata; actual examination boundary.

## Official source branch and path selection

[Official release 0.167.1](https://github.com/openai/codex/releases/tag/rust-v0.167.1) identifies tag `rust-v0.167.1`, short commit `0a94398`. The exact tagged files were fetched through the GitHub connector. Source identities returned by the connector are Git blob IDs, not installed-binary hashes. ˢʳᶜ

- [Tagged arg0 source](https://github.com/openai/codex/blob/rust-v0.167.1/codex-rs/arg0/src/lib.rs), blob `1abf467835e7367f5d2c6424093f13175ecda509`: `arg0_dispatch` invokes `prepare_path_env_var_with_aliases`; its error branch emits the matching warning and continues. `prepare_path_entry_for_codex_aliases` obtains Codex home, then `prepare_aliases_in_home` uses `tmp/arg0-<OS>`. On macOS that is `tmp/arg0-macos`. Propagated failures can come from home/root directory creation, setting directory permissions to 0700, temporary-directory creation, lock-file creation/open/locking, executable-path lookup or helper symlink creation. Cleanup failure has a separate best-effort warning. The warning does not distinguish those operations. ˢʳᶜ
- [Tagged home resolver](https://github.com/openai/codex/blob/rust-v0.167.1/codex-rs/utils/home-dir/src/lib.rs), blob `caa43569c78bae9f5cc875092f378f4d935b8063`: `find_codex_home_from_env` uses a nonempty `CODEX_HOME` override, otherwise the home directory plus `.codex`; overrides must exist, be directories and canonicalize. ˢʳᶜ
- [Tagged CLI entry point](https://github.com/openai/codex/blob/rust-v0.167.1/codex-rs/cli/src/main.rs), blob `1c3fe17c1cfb536c5402453f6efabd87548ea1e9`: `main` wraps `dispatch_cli` in `arg0_dispatch_or_else`; `dispatch_cli` then parses CLI arguments. This source order explains how startup alias handling can precede version/help argument handling. It is source behavior, not proof of the installed binary's exact internals. ˢʳᶜ

The warning was first located by exact-string search in the official repository's default-branch commit `ae50f973f51665c65bd86d393e7c09172c5f57a1`, then the release-tag file was fetched directly. Both returned the same arg0 Git blob. The tagged source, rather than an assumed current-branch implementation, is the basis above. ˢʳᶜ Source: actual connector search/fetch outputs.

## Read-only path observations and cause limits

A Python metadata-only check read `CODEX_HOME` presence/value and used `lstat` on the three relevant directories. It did not read directory contents, configuration, `.env`, authentication or key files. Current observations: ˢʳᶜ Source: actual metadata output.

| Current item | Result |
|---|---|
| `CODEX_HOME` | Not present in this metadata command's environment |
| `/Users/andre.richardson/.codex` | Directory; mode 0700; uid 501; gid 20; not a symlink |
| `/Users/andre.richardson/.codex/tmp` | Directory; mode 0755; uid 501; gid 20; not a symlink |
| `/Users/andre.richardson/.codex/tmp/arg0-macos` | Directory; mode 0700; uid 501; gid 20; not a symlink |

These are current metadata, not an observation of the earlier failed syscall or that earlier process's selected home. Existing directories and ordinary mode bits do not prove a sandbox permits permission changes, lock writes or symlink creation. The supplied task environment permits writes in specified workspace/temporary roots; `.codex/tmp/arg0-macos` is outside the listed writable roots. ˢʳᶜ Source: current metadata output; supplied filesystem permission profile; tagged operations above.

A sandbox denial during helper setup is consistent with that evidence, but the exact operation/path and denying layer are unproved. The function explicitly sets 0700 even when a directory currently has 0700; that is one source-level candidate operation, not an established cause. ⁱⁿᶠ Reason: the returned error lacks operation/path context, installed-source provenance is not authenticated, and tracing/reproduction are excluded. Fix: preserve this uncertainty; obtain existing operation-specific denial evidence, if available under a separately bounded read, before choosing any remedy.

No claim is made that `.codex` is wrongly owned, that Unix modes need changing, that aliases were partly created, or that a new run would succeed/fail. Those outcomes were not observed. ˢʳᶜ Source: actual metadata-only examination and no-rerun boundary.

## Remaining information and next boundary

- Missing operation-specific evidence: the original warning has no failed path/syscall. Next minimal information would be an already existing denial record identifying operation/path for that exact version-command process, with a verified time/process match. No such log was located or read in this task, and no log search/tracing is authorized by this report. ˢʳᶜ Source: original warning; bounded assignment.
- Missing installed-source authentication: release label/path plus matching source warning do not prove binary provenance. Next minimal information would be existing package/build provenance or an authenticated artifact identity comparison, before treating the tagged source as exact installed behavior. No download/reinstall/binary execution follows. ˢʳᶜ Source: observed link/version metadata and tagged-source identities; bounded assignment.
- If those existing records cannot identify the operation, a further runtime diagnostic would require separately approved scope. This task grants no rerun, alternate environment, home/config change, privilege escalation, source patch, syscall trace or permission request. ˢʳᶜ Source: parent explicit exclusions.

The parent can now distinguish the sourced failure class from the remaining exact-cause gap. No remedy or route choice is selected; all model-send, target-review, product, Sound and formal holds remain. ˢʳᶜ Source: tagged warning branch; parent scope.

## Sources opened and limits

Applied the already-opened OpenAI Docs skill's primary-source discipline. Its generic allowed-domain list names documentation domains; this task explicitly requested the official `openai/codex` repository/tag, so only that requested primary repository was added. No model/route resolver or new skill reference was needed. ˢʳᶜ Source: earlier fully opened skill; parent current request.

Opened release-page tag/commit metadata; fetched complete arg0/home-resolver source and examined the named production functions; fetched CLI first 110 lines and then extracted `main`/`dispatch_cli` from the fetched body. No complete CLI code or test-suite review is claimed, and no source tests were run. Read executable/link/directory metadata and the previous preflight opening only. No credentials/configuration contents, candidate input, source patch or runtime syscall evidence was read. Only this report was written. ˢʳᶜ Source: actual tool sequence.
