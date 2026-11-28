# Stored sign-in metadata — source-only safety check

**Answer:** a standalone file projection can be designed to return the declared auth_mode enum without invoking Codex auth code. It cannot establish effective authentication, valid subscription or account access. No extraction was performed; actual cached state remains unknown. The projection would still read bytes from a credential-bearing file, so it is not a promise that secret bytes are never touched. Proposed boundary. ⁱⁿᶠ Fix: parent confirms that exact file access is within authority and reviews the narrow extractor before use; keep effective-auth proof separate.

Source pin: openai/codex tag rust-v0.167.1, matching the installed version reported in the parent qualification. Source compatibility is not a reproducible-build/binary-origin attestation. Only public source/docs and earlier nonsecret qualification context were used. Source: parent task; pinned URLs below. ˢʳᶜ

## Exact schema and meaning

- [storage.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/login/src/auth/storage.rs), AuthDotJson: optional top-level auth_mode; the same document contains API keys/tokens/other credentials. get_auth_file joins the supplied Codex home with auth.json. FileAuthStorage::try_read_auth_json opens and parses the full document; it is not an enum-only interface. ˢʳᶜ
- [protocol/auth.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/protocol/src/auth.rs), AuthMode serialization: apikey, chatgpt, chatgptAuthTokens, headers, agentIdentity, personalAccessToken, bedrockApiKey, bedrockAccessKeys. A declared chatgpt value identifies stored OAuth mode, not current validity or entitlement. ˢʳᶜ
- [manager.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/login/src/auth/manager.rs), AuthDotJson::resolved_mode uses the explicit enum, else credential presence: personal-access-token → Bedrock key → Bedrock access keys → API key → ChatGPT. Missing enum is insufficient. CodexAuth::auth_mode normalizes external ChatGPT tokens; api_auth_mode preserves their kind. ˢʳᶜ

## Selection and side effects

- manager.rs load_auth selection: enabled CODEX_API_KEY → ephemeral auth → CODEX_ACCESS_TOKEN → configured persistent store, subject to policy. AuthManager/from_auth_dot_json can invoke external/token/identity loaders; these are not enum-only probes. ˢʳᶜ
- storage.rs AutoAuthStorage::load tries secure storage before file fallback; keyring backends load serialized credentials. A stale file enum can differ from the selected source; no file means unknown, not logged out. create_auth_storage selects file/keyring/auto/ephemeral. ˢʳᶜ
- [model-provider-info/src/lib.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/model-provider-info/src/lib.rs), ModelProviderInfo fields/api_key/to_api_provider: provider credentials, configured headers/commands and route settings are separate; a provider env_key obtains its own value. File metadata alone cannot certify request routing or billing. ˢʳᶜ
- **Do not use forced_login_method as a read-only guard.** manager.rs enforce_login_restrictions calls logout_with_message on mismatch; logout_all_stores clears ephemeral plus selected persistent storage through logout/delete. [Current auth docs, Enforce a login method or workspace](https://learn.chatgpt.com/docs/auth?surface=cli) explicitly say mismatch logs out and exits. ˢʳᶜ
- Logout/save paths can create locks, write/replace files, delete secure/file credentials; logout_with_revoke can also invoke revocation. [storage_commit.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/login/src/auth/storage_commit.rs), CommittedStorage::lock/save/delete; storage.rs FileAuthStorage::save and DirectKeyringAuthStorage::save/delete; manager.rs logout_with_revoke. None was called. ˢʳᶜ

## Narrow whitelist design — proposed, not implemented or authorized

1. Input is one parent-confirmed absolute Codex-home file path: <confirmed CODEX_HOME>/auth.json. Read only that explicitly approved regular file through a read-only descriptor; reject symlinks/unexpected file type/path changes rather than follow them. No directory scan, config traversal, keyring, environment-value lookup, CLI or Codex library import. ⁱⁿᶠ Fix: parent reviews descriptor/path checks and confirms the permitted path before any actual extraction.
2. Parse JSON locally; retain only the single top-level auth_mode. Allow only the eight schema values above; output declared_mode plus a fixed status. Missing/null becomes DECLARATION_ABSENT; invalid/duplicate/unknown values become fixed error codes. Never print raw unknown values, document text, token fields, account identifiers or parse exception excerpts. Do not reproduce resolved_mode's credential-presence fallback. ⁱⁿᶠ Fix: parent verifies whitelist/duplicate/error handling against synthetic noncredential examples before applying it to an authorized real file.
3. Output must say FILE_DECLARATION_ONLY; effective_method, validity, subscription and provider remain UNESTABLISHED. No persistence, loader, refresh, migration, logout, secret hash, credential-derived fingerprint or network request. ⁱⁿᶠ Fix: parent checks that the exact extractor/output has no other reads, calls or writes; this source study itself proves no runtime implementation behavior.

This design can avoid credential-changing Codex paths; it cannot turn an auth file into nonsecret filesystem metadata. If authorization forbids even reading credential-bearing bytes, this approach is unavailable; filesystem existence/type metadata cannot reveal the sign-in enum. ⁱⁿᶠ Fix: parent settles that precise access boundary rather than silently treating a full JSON read as harmless metadata.

## Required locations and honest limits

| Job | Minimum location / limitation |
|---|---|
| Declared file enum only | One confirmed home/auth.json; no file was checked here. File/backend provenance must be recorded. |
| Keyring/auto/ephemeral state | No extraction proposed; file projection does not inspect those stores. Return unknown; no fallback to keyring or loader. |
| Effective provider/source | Separate resolved settings/source precedence; excluded from this task. Parent's nonsecret config/name-presence report does not itself prove active runtime auth. |
| Subscription/model entitlement | No claim from enum; requires a separate authorized evidence route if later needed. This does not block proposing the diagnostic itself. |

The immediate unblocking job is an explicitly bounded declared-file-mode projection, if file-byte access is authorized; it is not login status, a model trial or effective-auth certification. Nothing here grants that access or execution permission. Source: parent task boundary and distinction above. ˢʳᶜ

## Examination record

Read the pinned schema/enum, relevant file/auto/keyring selection methods, auth-mode resolution, load_auth ordering, forced-restriction/logout paths, selected provider fields/api_key/to_api_provider and commit-side-effect functions. This is not a full auth-code audit. One auth.rs path and two old provider paths returned 404; util.rs retrieval failed; no conclusion relies on them. Current docs' storage/restriction sections were opened. Public source was inert evidence. Source: this task's web outputs. ˢʳᶜ

No actual auth.json/keyring/credential cache, account state, environment secret/value or fresh local config was read; no CLI/auth loader, network/refresh/model/API trial, helper, Git or settings action occurred. Official web retrieval and this report write only. Runtime model/effort remains unexposed; no cross-model claim. Source: actual tool record and parent boundary. ˢʳᶜ

Next: parent checks the cited schema/side-effect paths and decides the precise existing access boundary before any diagnostic extraction. No further worker action authorized. Source: bounded task. ˢʳᶜ
