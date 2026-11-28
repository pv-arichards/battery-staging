# One auth-file declaration read — permission proposal
Internal documentation candidate; not approved, not executed against credentials, and not a full CLI trial. Parent independent challenge precedes any client permission request. ˢʳᶜ Source: parent assignment.

Scope: ask permission for one local-process read of `/Users/andre.richardson/.codex/auth.json`, returning only a schema-whitelisted declared mode or UNKNOWN plus a fixed failure type. The program necessarily reads/parses credential-bearing bytes locally; it does not merely inspect filesystem metadata. ⁱⁿᶠ Fix: obtain explicit consent for those exact bytes and this exact code before execution.

Provenance: parent reports the user chose ChatGPT subscription, GPT-6.1 Sol / High, for proposal only; no model trial is authorized. Parent reports CODEX_HOME name absent, store/provider settings undeclared, and selected credential environment names absent; these were not reread here and do not establish effective auth. ˢʳᶜ Source: parent task/messages; model-choice call `call_236277d1041b4ef6ab264ace88337114` predates subscription choice.
Benefit is optional bounded cached-file-mode observation. Missing file, UNKNOWN or any non-chatgpt declaration means hold without correction or fallback; chatgpt still proves neither active store nor subscription validity, model eligibility, billing route or effective identity. ⁱⁿᶠ Fix: retain all later access/billing/capacity/run holds and separately qualify them before any proposed trial.

Sources: [pinned AuthDotJson/get_auth_file](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/login/src/auth/storage.rs) binds home/auth.json; [pinned AuthMode](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/protocol/src/auth.rs) supplies exactly the eight strings below. [manager.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.167.1/codex-rs/login/src/auth/manager.rs) resolved_mode fallback and load_auth precedence are intentionally not invoked. ˢʳᶜ
Python references: [open/flags/lstat/fstat/read](https://docs.python.org/3.14/library/os.html#os.open), [regular-file predicate](https://docs.python.org/3.14/library/stat.html#stat.S_ISREG), [JSON pairs/constant hooks](https://docs.python.org/3.14/library/json.html#json.loads), [isolated/no-site/no-bytecode flags](https://docs.python.org/3.14/using/cmdline.html#cmdoption-I). Apple [fcntl.h](https://raw.githubusercontent.com/apple-oss-distributions/xnu/main/bsd/sys/fcntl.h) defines O_NOFOLLOW_ANY as rejecting symlinks anywhere in path; Python exposes it on macOS. These document APIs, not local filesystem behavior. ˢʳᶜ

Exact proposed invocation: `/opt/homebrew/opt/python@3.14/bin/python3.14 -I -B -S -` with the following code on stdin; no saved parser file. Invocation unexecuted against credentials. ⁱⁿᶠ Fix: parent reviews this exact command/code before consent.
```python
import json, os, stat
PATH = "/Users/andre.richardson/.codex/auth.json"
ALLOWED = frozenset(("apikey", "chatgpt", "chatgptAuthTokens", "headers",
    "agentIdentity", "personalAccessToken", "bedrockApiKey", "bedrockAccessKeys"))
def unknown(reason):
    return {"declared_mode": "UNKNOWN", "failure": reason}
def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError()
        result[key] = value
    return result
def reject_constant(value):
    raise ValueError()
def project(raw):
    try:
        doc = json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                         parse_constant=reject_constant)
        if not isinstance(doc, dict):
            return unknown("INVALID_DOCUMENT")
        mode = doc.get("auth_mode")
        if isinstance(mode, str) and mode in ALLOWED:
            return {"declared_mode": mode}
        return unknown("MODE_UNESTABLISHED")
    except BaseException:
        return unknown("INVALID_DOCUMENT")
def stamp(info):
    return (info.st_dev, info.st_ino, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)
def read_declaration():
    fd = None
    try:
        if "CODEX_HOME" in os.environ:
            return unknown("HOME_OVERRIDE_PRESENT")
        names = ("O_RDONLY", "O_NOFOLLOW", "O_NOFOLLOW_ANY",
                 "O_NONBLOCK", "O_NOCTTY")
        if not all(hasattr(os, name) for name in names):
            return unknown("GUARDS_UNAVAILABLE")
        before = os.lstat(PATH)
        if not stat.S_ISREG(before.st_mode):
            return unknown("NOT_REGULAR")
        flags = 0
        for name in names:
            flags |= getattr(os, name)
        fd = os.open(PATH, flags)
        opened = os.fstat(fd)
        if not stat.S_ISREG(opened.st_mode) or stamp(before) != stamp(opened):
            return unknown("PATH_CHANGED")
        raw = os.read(fd, opened.st_size + 1)
        after = os.fstat(fd)
        if len(raw) != opened.st_size or stamp(opened) != stamp(after):
            return unknown("READ_CHANGED_OR_INCOMPLETE")
        return project(raw)
    except BaseException:
        return unknown("READ_FAILED")
    finally:
        if fd is not None:
            try:
                os.close(fd)
            except BaseException:
                pass
if __name__ == "__main__":
    print(json.dumps(read_declaration(), sort_keys=True))
```

Public output shapes: `{"declared_mode":"chatgpt"}` (or one of the other seven whitelist strings); otherwise `{"declared_mode":"UNKNOWN","failure":"MODE_UNESTABLISHED"}` or another fixed code visible above. No raw unexpected value, parse exception, token/key, profile/email/org, other secret-field presence, secret hash or file fingerprint is output. ˢʳᶜ Source: code and synthetic check below.
Pre-mortem and guards (proposed, not runtime proof): ⁱⁿᶠ Fix: fresh parent review and explicit one-read consent.
- Fails if wrong home/links/nonregular/FIFO path is used → guard with fixed path, CODEX_HOME name-only stop (no value), no-follow flags, lstat/fstat checks and nonblocking open; missing flags stop. No alternate path/store.
- Fails if replacement/change/short read creates ambiguous content → guard with device/inode/size/time comparison, one size-bound read and length check; stop on detected mismatch. Metadata checks do not prove a hostile writer cannot evade detection; fix by declining execution if that threat is in scope.
- Fails if malformed/duplicate/unknown mode causes secret fallback or disclosure → guard with duplicate/constant rejection, eight-value whitelist, missing/null/unexpected→UNKNOWN, fixed errors and no Codex resolved_mode.
- Fails if reading is mistaken for authentication → guard with declaration-only interpretation; no loader/keyring/refresh/network/login/logout/config change and no forced_login_method (its mismatch path can delete credentials: pinned manager.rs enforce_login_restrictions/logout_with_message).
- Fails if byte exposure or resource use is unacceptable → guard with explicit consent acknowledging transient full-document memory, no guaranteed erasure and possible OS read metadata/audit effects; no hostile-size/CPU bound is claimed. Decline this method if that residual is unacceptable; no automatic retry/fallback.

Actual documentation checks: complete code ast.parse PASS; only ALLOWED and four pure projection functions compiled/executed with json, excluding PATH, os/stat imports, stamp, read_declaration and main. 27 embedded synthetic cases PASS: eight modes with fake token sentinel; six null/type/unknown modes; two absent-mode/fake-credential cases; eleven malformed/root/duplicate/nonfinite/bad-UTF8 cases. Sentinel absent from every output. Command: same interpreter with `-I -B -S -`; check output `{"syntax":"PASS","synthetic_cases":27,"projection":"PASS","reader_defined_or_called":false,"selected_functions":["project","reject_constant","unique","unknown"]}`. ˢʳᶜ Source: this task's exec output, chunk bffbab.
Limits: no real auth path stat/open/read, keyring/env credential value, loader/CLI/model/network trial, symlink/FIFO/permission/race test or account check; OS guards remain source-backed and unexercised. Python docs retrieved are 3.14 branch (displayed 3.14.10), not an installed-patch attestation. Runtime worker model/effort unexposed. ˢʳᶜ Source: tool activity and retrievals.
Proposed consent wording for parent review only: “May this exact standalone program read the credential-bearing bytes of /Users/andre.richardson/.codex/auth.json once locally and return only the whitelisted declared auth_mode or fixed UNKNOWN failure? This does not authorize login, credential changes, network requests or a model trial.” ⁱⁿᶠ Fix: parent independently challenges the artifact before presenting this atomic request; no permission inferred from this draft.
