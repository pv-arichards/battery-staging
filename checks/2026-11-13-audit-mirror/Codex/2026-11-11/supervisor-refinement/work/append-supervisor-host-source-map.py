"""Append the source-only G1/G8 map; no CLI, server, model or probe launch."""
from pathlib import Path
import hashlib
import json
import plistlib
import re
import sys


TARGET = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/OPEN-PATHS.md')
EXPECTED_TARGET = '59d2705079bdcf78f3a7da472f6469d87f97f09bd090115187e1dd1f1e041b20'
RESOURCE = Path('/Applications/ChatGPT.app/Contents/Resources/codex-cli')
BINARY = RESOURCE / 'CodexCLI.app/Contents/MacOS/codex'
EXPECTED_BINARY = 'a636331ed87605efc4cf84028ac2884a75363f9d10ead63cffb57ea0016d486e'
HEADING = '## Installed host source map — G1/G8 — 2026-11-11'
APPENDIX = '''
## Installed host source map — G1/G8 — 2026-11-11

Static source inspection only: declared requests and notifications do not establish mandatory routing, pre-execution withholding or coverage of this running chat. The full mission remains preventing substitution of Jackson's requested outcome; a command-only result cannot replace it. Sources: [SPEC, “Purpose and boundary”](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md); request/event sources below. ˢʳᶜ

### Static provenance

The exact recorded binary, `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`, was read and hashed without execution: SHA-256 `a636331ed87605efc4cf84028ac2884a75363f9d10ead63cffb57ea0016d486e`, matching the recorded fingerprint. [Package metadata](/Applications/ChatGPT.app/Contents/Resources/codex-cli/codex-package.json) declares version `0.167.0-alpha.3.2`, target `aarch64-apple-darwin`; the [entrypoint wrapper](/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex) directs execution to that binary. [CLI bundle metadata](/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/Info.plist) declares bundle version `1`; [outer app metadata](/Applications/ChatGPT.app/Contents/Info.plist) declares version `26.1103.60933`, build `25894`. These are file-declared versions, not runtime version output. ˢʳᶜ

The prior offline schema-export provenance is recorded in [investigation notes](</Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/Claude reliability investigation notes.md>), “Bounded installed-client protocol inspection” and “Installed capability results — stop before a controller build.” This check did not regenerate schemas. Retained published docs and the generated installed-artifact snapshot are distinct sources; differences do not establish global or current capability absence. ˢʳᶜ

### Declared surfaces and limits

| Surface | Installed schema / retained documentation | Limit |
|---|---|---|
| Commands | `item/commandExecution/requestApproval` carries thread/turn/item identity and sometimes a distinct `approvalId`. `PermissionsRequestApprovalResponse.strictAutoReview` describes subsequent commands in that turn. [Requests][requests]; [permission response][permissions]. ˢʳᶜ | Activation, actual withholding and non-command coverage remain unproved. |
| File changes | `item/fileChange/requestApproval`; `fileChange` items carry changes/status. [Requests][requests]; [notifications][notifications]. ˢʳᶜ | Retained app-server docs make approval settings-dependent; request presence does not require every edit to pause. |
| Connectors/MCP | `mcpToolCall` records server/tool/arguments and optional connector context. Retained docs describe app approval through `item/tool/requestUserInput`; `mcpServer/elicitation/request` is separate. [Requests][requests]; [notifications][notifications]; [app-server docs][appdocs], “MCP tool-call approvals (apps).” ˢʳᶜ | Observation, elicitation and mandatory goal-alignment review are different; complete connector mediation is unproved. |
| Client tools | `item/tool/call` dispatches a dynamic call to the client. [Requests][requests]; [response][dynamicresponse]. ˢʳᶜ | Retained docs describe experimental `thread/start.dynamicTools`; that registration property is absent from the inspected [ThreadStartParams export][threadstart]. Installed registration linkage is unestablished, not globally disproved. |
| Delegation | Installed `ThreadItem` uses `collabAgentToolCall`, `senderThreadId`, `receiverThreadIds` and agent states. [Notifications][notifications]. ˢʳᶜ | Retained docs instead describe `collabToolCall`. Neither shape proves child enrollment or pre-spawn veto. |
| Replies | `agentMessage` and `item/agentMessage/delta` expose text; message phase may be unknown. [Notifications][notifications]. ˢʳᶜ | No mandatory pre-display reply-approval request was identified in the inspected request union. Notification is not veto. |

[Retained hooks docs][hookdocs], “Tool coverage,” exclude hosted tools from the local-function hook path, do not repeat PreToolUse for later write_stdin input, and allow specialized opt-outs. “SubagentStart” says continue:false does not prevent starting; “PreModelRequest and PostModelRequest” are diagnostic only. [Native command schemas][requests] separately describe writeStdin approvals, so the hook gap does not prove that all stdin control is absent. Eligibility and enforcement remain unproved. ˢʳᶜ

### G8: correlation is not a release

[JSONRPCResponse][rpcresponse] associates a result with a request id; it does not establish an approval verdict. `serverRequest/resolved` also covers cleared requests. [Automatic-review started][reviewstarted] and [completed][reviewcompleted] shapes expose reviewId, threadId, turnId, action, explicit review status and nullable targetItemId. Network/execve/stdin exceptions prevent assuming one review always corresponds to one item. These unstable shapes must be distinguished from actual reviewed action/result evidence. Sources: those schemas; [app-server docs][appdocs], “Approvals” and “tool/requestUserInput.” ˢʳᶜ

### Next authorization boundary — full-mission contract preparation only

Proposed next permission scope: prepare a coverage-and-acceptance contract for the original full mission, incorporating settled requirements and the three accepted future evaluation requirements. It would identify required action/checkpoint classes, delegated and existing-session coverage, evidence/decision/action/result linkage, unavailable or unusable review handling, direct reporting, and the actual goal-substitution failure alongside legitimate work. Unsupported paths would stay explicit. This is a proposed documentation scope, not a selected API/controller design or revival of the narrower command-probe plan. ⁱⁿᶠ Fix: obtain approval for that bounded preparation before writing the contract.

Preparation remains unapproved; no harness code, probe, test/model/server execution, settings change, installation, Git write or activation follows from this map. Empirical proof remains separately held. Source: [SPEC, “Purpose and boundary,” “Required operating contract” and “Open work; no default decisions”](/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/SPEC.md). ˢʳᶜ

[requests]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/ServerRequest.json
[notifications]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/ServerNotification.json
[permissions]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/PermissionsRequestApprovalResponse.json
[dynamicresponse]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/DynamicToolCallResponse.json
[threadstart]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/v2/ThreadStartParams.json
[rpcresponse]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/JSONRPCResponse.json
[reviewstarted]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/v2/ItemGuardianApprovalReviewStartedNotification.json
[reviewcompleted]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/protocol/v2/ItemGuardianApprovalReviewCompletedNotification.json
[hookdocs]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/research/2026-11-11-research-supervisor-host-applicability-a/sources/s1.txt
[appdocs]: /Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/research/2026-11-11-research-supervisor-host-applicability-a/sources/s2.txt
'''


def prepare():
    raw = TARGET.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED_TARGET:
        raise RuntimeError('OPEN-PATHS changed since source read; inspect before appending.')
    original = raw.decode('utf-8')
    if HEADING in original:
        raise RuntimeError('Source-map appendix already exists.')
    if hashlib.sha256(BINARY.read_bytes()).hexdigest() != EXPECTED_BINARY:
        raise RuntimeError('Recorded binary fingerprint changed; source assertion requires recheck.')
    metadata = json.loads((RESOURCE / 'codex-package.json').read_text())
    if (metadata['version'], metadata['target'], metadata['entrypoint']) != ('0.167.0-alpha.3.2', 'aarch64-apple-darwin', 'bin/codex'):
        raise RuntimeError('Package metadata changed.')
    wrapper = (RESOURCE / metadata['entrypoint']).read_text()
    if 'exec "$bin_dir/../CodexCLI.app/Contents/MacOS/codex" "$@"' not in wrapper:
        raise RuntimeError('Entrypoint no longer directs to the inspected binary.')
    cli = plistlib.loads((RESOURCE / 'CodexCLI.app/Contents/Info.plist').read_bytes())
    app = plistlib.loads(Path('/Applications/ChatGPT.app/Contents/Info.plist').read_bytes())
    if cli.get('CFBundleVersion') != '1' or (app.get('CFBundleShortVersionString'), app.get('CFBundleVersion')) != ('26.1103.60933', '25894'):
        raise RuntimeError('Bundle metadata changed.')
    for target in re.findall(r'!?(?:\[[^\]]*\]\(([^)]+)\)|^\[[^\]]+\]: (.+)$)', APPENDIX, re.M):
        value = next(s for s in target if s)
        if not Path(value.split('#', 1)[0].strip('<>')).exists():
            raise RuntimeError(f'Appendix source link does not resolve: {value}')
    return original, original + ('' if original.endswith('\n') else '\n') + APPENDIX


def main():
    if sys.argv[1:] not in ([], ['--check']):
        raise SystemExit('Use no arguments to append, or --check for read-only preflight.')
    original, updated = prepare()
    if sys.argv[1:] == ['--check']:
        print('PASS: static provenance, target baseline and appendix source paths verified; no target write.')
        return
    if TARGET.read_text() != original:
        raise RuntimeError('Concurrent target change; refusing append.')
    TARGET.write_text(updated)
    print(f'APPENDED: {TARGET}')


if __name__ == '__main__':
    main()
