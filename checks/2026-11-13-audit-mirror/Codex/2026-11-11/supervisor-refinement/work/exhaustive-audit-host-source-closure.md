# Host-source closure: declarations, applicability and limits

Status: bounded source inspection for the supervisor audit, 2026-11-12. No aggregate package verdict, execution, probe, host connection, model call, settings change or authorization follows. This report leaves the manually submitted external-review packet unchanged. Source: delegated task boundaries and read-only commands for this closure. ˢʳᶜ

## Material results

- The saved `v2/ThreadShellCommandParams.json`, `properties.command.description`, explicitly says the thread shell command runs “unsandboxed with full access rather than inheriting the thread sandbox policy.” The same snapshot declares standalone `command/exec`, follow-up stdin/termination, direct `fs/*` mutation and `mcpServer/tool/call` client routes. These are control-plane declarations; no worker exposure, bypass or running-host availability was established. Source: those actual schema bodies and `ClientRequest.json` method branches. ˢʳᶜ
- Applicability of these additional routes must remain explicit when assessing the existing all-route mission. They do not automatically expand the accepted restricted MVP or require implementing every interface. The actual Claude worker, saved Codex control plane and Codex self-application are distinct subjects. ⁱⁿᶠ Fix: parent maps each route to the accepted boundary and retains inapplicable, unavailable or unproved labels rather than silently treating it as mediated.
- `v2/ThreadReadResponse.json#/definitions/Thread` explicitly describes `model` and `reasoningEffort` as configured/latest persisted settings, “not per-turn execution telemetry.” `subAgentActivity.model` is described as resolved at creation, whereas `collabAgentToolCall.model` is requested. `ModelVerificationNotification` only verifies `trustedAccessForCyber`; it is not general model-identity attestation. Source: actual definitions in ThreadReadResponse, ItemCompletedNotification and ModelVerificationNotification. ˢʳᶜ
- No new native supervision proof was obtained. The inspected request union has no identified general pre-display reply approval, generic supervisory enrollment or bound hold/release request. This is bounded absence from that union, not a claim that such mechanisms cannot exist elsewhere or under different names. Source: `ServerRequest.json` complete method inventory and relevant actual parameter declarations; `OPEN-PATHS.md / Installed host source map`. ˢʳᶜ

## Source universe and provenance

Canonical root (`C`): `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision`.
Personal source root (`B`): `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor`.
All short protocol filenames below resolve under `C/protocol/`; named JSON properties/definitions are exact source anchors. Source: opened files and path enumeration. ˢʳᶜ

| Source | Inspection credit and limit |
|---|---|
| C/INDEX.md | Full body reopened; explicitly defines every protocol descendant as metadata-only and reading aids as derived, not originals. Initial held wording is qualified by later supersession paragraph. ˢʳᶜ |
| C/RESEARCH.md | Full body reopened; bounded evidence shortlist, candidate/non-adoption limits and four original research record pointers; later invocation/skills records separately enumerated. Its research sources are not installed/native proof. ˢʳᶜ |
| work/exhaustive-audit-baseline.json | Manifest/index inspected; 322 generated JSON paths enumerated anew. Fingerprints are byte identity evidence, not semantic review or execution evidence. ˢʳᶜ |
| Protocol manifest | Bounded filename scan for INDEX/manifest/sources.json/record.md found no separate named protocol-manifest file; canonical INDEX, baseline file inventory and freshly enumerated protocol filenames supply this ledger. This is not a universal absence claim. ˢʳᶜ |
| B/OPEN-PATHS.md | Installed-host source-map section and linked sources reopened; earlier full package reads documented in exhaustive-audit-capabilities.md remain separate. ˢʳᶜ |
| B/SUPERVISOR-EVIDENCE-MAP.md; SUPERVISOR-INTERFACE-INVENTORY.md | Existing audit reads and host-route/source/limitation sections consulted; large new aggregate match output truncated and is NOT credited as fresh complete reads. ˢʳᶜ |
| Investigation notes / Bounded installed-client protocol inspection; Installed capability results — stop before a controller build | Original bounded export provenance reopened: offline metadata export, not a controller or model/server session. No regeneration or fresh binary execution here. ˢʳᶜ |

OPEN-PATHS records package metadata version `0.167.0-alpha.3.2` for `aarch64-apple-darwin`, outer app `26.1103.60933` build `25894`, recorded binary SHA-256 `a636331ed87605efc4cf84028ac2884a75363f9d10ead63cffb57ea0016d486e`. These are sourced historical/static provenance, not a fresh runtime version or independent rehash in this closure. Sources: OPEN-PATHS / Static provenance and investigation-note sections above. ˢʳᶜ

## Claim-to-declaration traceability

| Obligation / route | Actual source and excerpt/shape | Applicability and correction direction |
|---|---|---|
| Admission/configuration | v1/InitializeParams: initialize capabilities include experimentalApi, notification opt-outs and requiredHumanApproval; human approvals require experimental API and one-time person decision. ThreadStartParams/ThreadResumeParams expose model/provider/config/approval/sandbox overrides. ˢʳᶜ | Establishes shapes, not enrollment of the current worker. No dynamicTools root property identified; definitions existing elsewhere do not establish registration linkage. Additional properties are not generally prohibited, so absence is not proof rejection. Retain local linkage unproved. |
| Command approval | CommandExecutionRequestApprovalParams: thread/turn/item plus nullable approvalId, kind/network/context; CommandExecutionApprovalDecision branches distinguish decline (continue) from cancel (interrupt). PermissionsRequestApprovalResponse.strictAutoReview: subsequent commands in that turn. ˢʳᶜ | No all-tool goal review follows. Correlate approval callbacks separately from item IDs; actual pre-execution withholding remains unproved. |
| File edits | FileChangeRequestApprovalParams and fileChange ThreadItem; grantRoot describes its present honoring as unclear; FileChangeOutputDeltaNotification says server no longer emits it. ˢʳᶜ | Avoid depending on deprecated file text events or treating grantRoot as proven. Final item/change records are schema evidence only. |
| Permission requests | RequestPermissionProfile, GrantedPermissionProfile, PermissionGrantScope; filesystem read/write/deny entries and optional network. Response scopes turn/session. ˢʳᶜ | Permission grant is not user-goal approval or independent review. No policy mutation/activation performed. |
| Apps and MCP | ToolRequestUserInputParams isBlocking and questions; McpServerElicitationRequestParams separate form/url modes with optional turn; DynamicToolCallParams and McpServerToolCallParams separate dispatch. ˢʳᶜ | User question, server elicitation, dynamic dispatch and direct client MCP invocation are different routes. No universal mediation proved. |
| Review/status/correlation | GuardianApprovalReviewAction command/execve/writeStdin/applyPatch/network/MCP/requestPermissions; review status inProgress/approved/denied/timedOut/aborted; decision source agent; nullable targetItemId; ServerRequestResolved only request/thread IDs; JSONRPCResponse.result arbitrary. ˢʳᶜ | Agent userAuthorization assessment is not Jackson approval. Resolved includes cleanup; neither RPC success nor resolved implies approved. Actual action result remains separate. |
| Guardian override | ThreadApproveGuardianDeniedActionParams event is untyped serialized GuardianAssessmentEvent plus threadId; response empty object. ˢʳᶜ | Exact event validation/identity/permission cannot be derived from this export. Do not present as generic bound supervisory release. |
| Reply observation | agentMessage text, nullable MessagePhase; phase description warns providers are inconsistent; AgentMessageDeltaNotification text keyed to item/thread/turn. ˢʳᶜ | Observation is not pre-display veto or receipt in supervisor chat; missing phase is unknown. |
| Delegation | collabAgentToolCall sender/receiver arrays, requested model/effort, last-known states; subAgentActivity has resolved-at-creation fields when available. ˢʳᶜ | No pre-spawn veto, inherited mission enrollment or descendant-stop guarantee follows. Older records may omit identities. |
| Turn correction/cancel | TurnSteerParams expectedTurnId guards mismatched active turn; TurnInterruptParams threadId/turnId and empty response; Turn status interrupted. ˢʳᶜ | No effect rollback, child cancellation, stale hold release or exact-action confirmation follows from interruption request alone. |
| Reviewer invocation | ReviewStartParams custom/diff targets and inline delivery; ReviewStartResponse supplied thread and Turn. ˢʳᶜ | Separate review context requires caller to create/fork thread. No completed Battery train or different model follows. |
| History/recovery | ThreadReadParams includeTurns deprecated for paginated threads; turns/list defaults summary and descending; items/list cursor, order and nextCursor; TurnItemsView full means persisted available items. ˢʳᶜ | Recent summary or one page is not complete source evidence. Full persisted history is not hidden reasoning or guaranteed transport completeness. |
| Failure | ErrorNotification.willRetry; TurnError, CodexErrorInfo includes retry exhaustion, budget/context/sandbox/auth and catchalls; TurnStatus distinguishes failure/interruption/completion. ˢʳᶜ | Error event may leave turn active for retry. No native fail-closed behavior can be inferred solely from enum names. |
| Hooks | HookCompletedNotification HookRunSummary status/entries, sync/async, handler types, sources include managed policy/cloud/plugin; current hook docs have explicit coverage/failure limits. ˢʳᶜ | Hook name/event presence is neither enabled config nor mandatory enforcement. |
| Standalone commands | CommandExecParams: argv command, default configured sandbox, own processId/output/time caps, optional disableTimeout; CommandExecOutputDeltaNotification connection-scoped termination on disconnect. ˢʳᶜ | Not a thread item or a generic descendant-stop guarantee. Schema does not establish which worker can invoke this client API or its approval interception. |
| Thread shell | ThreadShellCommandParams command description explicitly full-access unsandboxed; timeout defaults one hour; RPC acknowledgement does not wait. ˢʳᶜ | Important alternate control-plane category. Not evidence current Claude worker or a model tool can access it. Classify applicability before any future host proof. |
| Direct filesystem/MCP | FsWriteFile/CreateDirectory/Remove/Copy params carry host paths and payload; McpServerToolCallParams carries server/thread/tool/arguments. ˢʳᶜ | These declarations supply no approval receipt or all-route interception guarantee. Existing MVP boundary governs what is in scope; do not import new implementation requirements. |
| Attachments | ThreadAttachmentAddParams describes creating/locating an attachment on its owning thread: attachmentType, identityKey, arbitrary payload, threadId. ˢʳᶜ | Correction: my preliminary message called this a file attachment before reading the body. Actual declaration is generic; no supervisory enrollment/hold authority is shown. Changed stance rests on this actual source. |
| Goal/compaction/injection | ThreadGoalSetParams says missing origin provenance does not supply user authorization; tokenBudget field; ThreadCompactStartParams threadId; ThreadInjectItemsParams raw model-visible history items. ˢʳᶜ | No schedule, automatic restart, compaction-safe authority or budget enforcement proof follows. These are adjacent control routes, not adopted supervisor implementation. |
| Identity/telemetry | Thread model/effort configured not per-turn; model/rerouted reason highRiskCyberActivity; model/verification only trustedAccessForCyber; raw-response completed marked internal-only. ˢʳᶜ | Do not claim model diversity or reviewer identity from configured label or cyber verification. Actual execution identity remains separately unproved. |

## Current documentation versus saved snapshots

Current official documentation opened during this independent lane is inventoried with URLs in `work/exhaustive-audit-capabilities.md`, public-source universe and missed-category table. It is current documentation, not installed-version certification. In this closure, saved original host S1/S2 sections were reopened directly rather than deriving their claims from rendered reading aids. Sources: those actual reads and prior lane report. ˢʳᶜ

| Primary URL / source | Saved/current comparison and bound |
|---|---|
| https://learn.chatgpt.com/docs/hooks | Saved host sources/s1.txt: Tool coverage; SubagentStart; PreModelRequest/PostModelRequest; Interrupt; PostToolUse/code mode. Hosted tools excluded, later stdin no new prehook, specialized opt-outs, subagent-start not veto, model hooks diagnostic. Current official relevant sections previously opened in this lane retain these documented limits. Neither proves installed activation. ˢʳᶜ |
| https://learn.chatgpt.com/docs/app-server | Saved sources/s2.txt: initialization, events/opt-outs, approvals, dynamic tools, MCP app approvals, review/interrupt/errors. dynamicTools registration documented but absent named root property in inspected snapshot. Saved/current docs list collabToolCall versus snapshot collabAgentToolCall. Keep version-specific shapes separate. ˢʳᶜ |
| https://learn.chatgpt.com/docs/agent-approvals-security | Current docs previously read: untrusted retired; saved AskForApproval still contains untrusted. This is a version/applicability difference, not proof snapshot enum works now. No policy is changed. ˢʳᶜ |
| https://learn.chatgpt.com/docs/sandboxing/auto-review | Current official page previously read: eligible requests, already-permitted actions bypass review, compact visible evidence not hidden reasoning, timeout distinct from denial. Current documentation remains local-version-unproved. ˢʳᶜ |
| https://learn.chatgpt.com/docs/config-reference and /subagents | Current documented role/model/tool restriction/inheritance capabilities previously read; no current effective config or matching installed implementation established by schema roots. ˢʳᶜ |

No public method/document name licenses operations here. Current docs' experimental process/spawn is mentioned in saved S2 but no matching individual ProcessSpawnParams filename was in this 322-file inventory; process output/exit declarations do exist and were opened. This bounded mismatch does not prove runtime absence or availability. Source: saved S2 method list, complete protocol path enumeration and process notification bodies. ˢʳᶜ

## Saved research originals and reading aids

The canonical INDEX defines sources/ as original copies and *-reading.txt as aids. Six research record/source-inventory pairs were enumerated; the host-applicability and invocation/model inventories were opened completely in this lane. The other four record inventories were not newly semantically reread for this host-only closure. Enumeration does not earn reading credit. Source: C/INDEX, actual inventory reads and path enumeration. ˢʳᶜ

| Research record | Original reading credit in this closure | Remaining scope |
|---|---|---|
| supervisor-host-applicability-a | sources.json full; record.md full after bounded reopen; original sources/s1.txt and s2.txt relevant sections above, not full long documents. ˢʳᶜ | s3/s4/s5 saved bodies not newly reopened here: material native approval/security claims have current official doc support in prior lane; exact saved wording beyond those claims remains uncredited. s6/s7/s8 research/Google/incident originals not reopened for this closure. No fresh historical evaluation/incident claim is asserted from them. |
| supervisor-invocation-models-an | sources.json full in this lane; local skill bodies separately read in capabilities report; current docs direct reads credited there. ˢʳᶜ | No saved model marketing/capacity/effort benchmark assertion is newly validated here. Saved primary model/deployment/reasoning originals remain uncredited by this closure. |
| supervisor-framework-examples | paths/index only in closure. ˢʳᶜ | Framework mechanisms are candidate examples outside current installed host claim chain; do not count as native evidence. Original body fidelity remains prior research author evidence, not this closure's independent validation. |
| enforceable-supervision-control | paths/index only. ˢʳᶜ | Same boundary: research mechanisms, not current Codex/Claude mediation evidence. |
| supervisor-evaluation-and-revie | paths/index only. ˢʳᶜ | No current empirical/benchmark/evaluation conclusion validated by this closure. |
| skills-sh-supervisor-candidates | paths/index only here; installed bodies fully reviewed separately in capabilities report. ˢʳᶜ | Candidate web research is not installed/adopted proof; do not count its reading aids as originals. |

Any saved primary claim not revalidated by actual current direct documentation reads or the original sections explicitly opened above remains unproved by this closure. ⁱⁿᶠ Fix: parent retains it as prior-source evidence or commissions a separately bounded original-body audit if it materially supports an aggregate conclusion; do not silently upgrade it.

## Exact schema reading ledger

R = root declaration fully displayed/read (excluding bulk definitions), plus selected definitions listed below; exception: ClientRequest/ServerRequest/ServerNotification were read as complete method-to-parameter inventories, not as full duplicated branch/definition bodies. U = related/adjacent boundary inventory only; body not read for this closure. X = unrelated to the requested host-control dependency or optional product administration; inventory only, body not read. Unread response wrappers/shared copies do not support claims. Source: bounded JSON read commands and complete path enumeration. ˢʳᶜ

Selected definitions actually read: initialization ClientInfo/InitializeCapabilities; AskForApproval/ApprovalsReviewer/SandboxMode/DynamicToolSpec/ReviewDelivery/ReviewTarget; command/file decisions and command kind/network context; permission request/granted filesystem/network profiles/scopes/path entries; question/answer/options; MCP elicitation actions; dynamic output content; GuardianApprovalReview/Action/Status/DecisionSource/Risk/UserAuthorization; ThreadStatus/activeflags; Turn/status/error/CodexErrorInfo/nonsteerablekind; ThreadItem full branch declarations; command/patch/MCP/dynamic/collab statuses and states/tools; SubAgentActivityKind; AgentMessageDelivery/MessagePhase/LegacyAppPathString; SandboxPolicy/AbsolutePathBuf; Thread/TurnItemsView/ThreadItemEntry/ThreadItemsListCursor; HookCompletedNotification entire definitions; ReviewDecision; ModelVerification/ModelRerouteReason. Shared nested definitions not named here remain unread unless independently credited in the prior capabilities audit. Source: actual printed JSON bodies, not recursive semantic-read inference. ˢʳᶜ

The two aggregate schema bundles are U: their duplication does not create independent proof or require ceremony reads of every product definition. U thread lifecycle/goal/history/settings and config/model/permission/MCP/hook schemas are adjacent potential dependencies, not claimed fully reviewed; R bodies above close only the named claims. X account/auth/billing/marketplace/plugin/skill administration, feedback/search/UI/Windows setup are outside this requested declaration closure. This ledger explicitly preserves all unread sources rather than calling 322 hashes 322 content audits. ˢʳᶜ

Inventory: **322 files: 88 R; 135 U; 99 X**. Enumeration count only; no runtime coverage claim. ˢʳᶜ

| Relative schema path | Credit |
|---|---|
| `ApplyPatchApprovalParams.json` | R |
| `ApplyPatchApprovalResponse.json` | R |
| `AttestationGenerateParams.json` | X |
| `AttestationGenerateResponse.json` | X |
| `ChatgptAuthTokensRefreshParams.json` | X |
| `ChatgptAuthTokensRefreshResponse.json` | X |
| `ClientNotification.json` | R |
| `ClientRequest.json` | R |
| `CommandExecutionRequestApprovalParams.json` | R |
| `CommandExecutionRequestApprovalResponse.json` | R |
| `DynamicToolCallParams.json` | R |
| `DynamicToolCallResponse.json` | R |
| `ExecCommandApprovalParams.json` | R |
| `ExecCommandApprovalResponse.json` | R |
| `FileChangeRequestApprovalParams.json` | R |
| `FileChangeRequestApprovalResponse.json` | R |
| `FuzzyFileSearchParams.json` | X |
| `FuzzyFileSearchResponse.json` | X |
| `FuzzyFileSearchSessionCompletedNotification.json` | X |
| `FuzzyFileSearchSessionUpdatedNotification.json` | X |
| `JSONRPCError.json` | R |
| `JSONRPCErrorError.json` | R |
| `JSONRPCMessage.json` | U |
| `JSONRPCNotification.json` | R |
| `JSONRPCRequest.json` | R |
| `JSONRPCResponse.json` | R |
| `McpServerElicitationRequestParams.json` | R |
| `McpServerElicitationRequestResponse.json` | R |
| `PermissionsRequestApprovalParams.json` | R |
| `PermissionsRequestApprovalResponse.json` | R |
| `RequestId.json` | R |
| `ServerNotification.json` | R |
| `ServerRequest.json` | R |
| `ToolRequestUserInputParams.json` | R |
| `ToolRequestUserInputResponse.json` | R |
| `codex_app_server_protocol.schemas.json` | U |
| `codex_app_server_protocol.v2.schemas.json` | U |
| `v1/InitializeParams.json` | R |
| `v1/InitializeResponse.json` | R |
| `v2/AccountLoginCompletedNotification.json` | X |
| `v2/AccountRateLimitsUpdatedNotification.json` | X |
| `v2/AccountUpdatedNotification.json` | X |
| `v2/AgentMessageDeltaNotification.json` | R |
| `v2/AppListUpdatedNotification.json` | X |
| `v2/AppsInstalledParams.json` | X |
| `v2/AppsInstalledResponse.json` | X |
| `v2/AppsListParams.json` | X |
| `v2/AppsListResponse.json` | X |
| `v2/AppsReadParams.json` | X |
| `v2/AppsReadResponse.json` | X |
| `v2/AuthRecoveryNotification.json` | X |
| `v2/CancelLoginAccountParams.json` | X |
| `v2/CancelLoginAccountResponse.json` | X |
| `v2/CommandExecOutputDeltaNotification.json` | R |
| `v2/CommandExecParams.json` | R |
| `v2/CommandExecResizeParams.json` | U |
| `v2/CommandExecResizeResponse.json` | U |
| `v2/CommandExecResponse.json` | R |
| `v2/CommandExecTerminateParams.json` | R |
| `v2/CommandExecTerminateResponse.json` | U |
| `v2/CommandExecWriteParams.json` | R |
| `v2/CommandExecWriteResponse.json` | U |
| `v2/CommandExecutionOutputDeltaNotification.json` | R |
| `v2/ConfigBatchWriteParams.json` | U |
| `v2/ConfigReadParams.json` | U |
| `v2/ConfigReadResponse.json` | U |
| `v2/ConfigRequirementsReadResponse.json` | U |
| `v2/ConfigValueWriteParams.json` | U |
| `v2/ConfigWarningNotification.json` | U |
| `v2/ConfigWriteResponse.json` | U |
| `v2/ConsumeAccountRateLimitResetCreditParams.json` | X |
| `v2/ConsumeAccountRateLimitResetCreditResponse.json` | X |
| `v2/ContextCompactedNotification.json` | R |
| `v2/DeprecationNoticeNotification.json` | U |
| `v2/EnvironmentConnectionNotification.json` | U |
| `v2/ErrorNotification.json` | R |
| `v2/ExperimentalFeatureEnablementSetParams.json` | X |
| `v2/ExperimentalFeatureEnablementSetResponse.json` | X |
| `v2/ExperimentalFeatureListParams.json` | X |
| `v2/ExperimentalFeatureListResponse.json` | X |
| `v2/ExternalAgentConfigDetectParams.json` | X |
| `v2/ExternalAgentConfigDetectResponse.json` | X |
| `v2/ExternalAgentConfigImportCompletedNotification.json` | X |
| `v2/ExternalAgentConfigImportHistoriesReadResponse.json` | X |
| `v2/ExternalAgentConfigImportHistoryRecordParams.json` | X |
| `v2/ExternalAgentConfigImportHistoryRecordResponse.json` | X |
| `v2/ExternalAgentConfigImportParams.json` | X |
| `v2/ExternalAgentConfigImportProgressNotification.json` | X |
| `v2/ExternalAgentConfigImportResponse.json` | X |
| `v2/FeedbackSaveParams.json` | X |
| `v2/FeedbackSaveResponse.json` | X |
| `v2/FeedbackUploadParams.json` | X |
| `v2/FeedbackUploadResponse.json` | X |
| `v2/FileChangeOutputDeltaNotification.json` | R |
| `v2/FileChangePatchUpdatedNotification.json` | R |
| `v2/FsChangedNotification.json` | U |
| `v2/FsCopyParams.json` | R |
| `v2/FsCopyResponse.json` | U |
| `v2/FsCreateDirectoryParams.json` | R |
| `v2/FsCreateDirectoryResponse.json` | U |
| `v2/FsGetMetadataParams.json` | U |
| `v2/FsGetMetadataResponse.json` | U |
| `v2/FsReadDirectoryParams.json` | U |
| `v2/FsReadDirectoryResponse.json` | U |
| `v2/FsReadFileParams.json` | U |
| `v2/FsReadFileResponse.json` | U |
| `v2/FsRemoveParams.json` | R |
| `v2/FsRemoveResponse.json` | U |
| `v2/FsUnwatchParams.json` | U |
| `v2/FsUnwatchResponse.json` | U |
| `v2/FsWatchParams.json` | U |
| `v2/FsWatchResponse.json` | U |
| `v2/FsWriteFileParams.json` | R |
| `v2/FsWriteFileResponse.json` | U |
| `v2/GatewayOAuthCancelResponse.json` | X |
| `v2/GatewayOAuthChangedNotification.json` | X |
| `v2/GatewayOAuthLoginResponse.json` | X |
| `v2/GatewayOAuthReadResponse.json` | X |
| `v2/GetAccountParams.json` | X |
| `v2/GetAccountRateLimitsResponse.json` | X |
| `v2/GetAccountResponse.json` | X |
| `v2/GetAccountTokenUsageResponse.json` | X |
| `v2/GetWorkspaceMessagesResponse.json` | X |
| `v2/GuardianWarningNotification.json` | R |
| `v2/HookCompletedNotification.json` | R |
| `v2/HookStartedNotification.json` | R |
| `v2/HooksListParams.json` | U |
| `v2/HooksListResponse.json` | U |
| `v2/ItemCompletedNotification.json` | R |
| `v2/ItemGuardianApprovalReviewCompletedNotification.json` | R |
| `v2/ItemGuardianApprovalReviewStartedNotification.json` | R |
| `v2/ItemStartedNotification.json` | R |
| `v2/ListMcpServerStatusParams.json` | U |
| `v2/ListMcpServerStatusResponse.json` | U |
| `v2/LoginAccountParams.json` | X |
| `v2/LoginAccountResponse.json` | X |
| `v2/LogoutAccountResponse.json` | X |
| `v2/MarketplaceAddParams.json` | X |
| `v2/MarketplaceAddResponse.json` | X |
| `v2/MarketplaceRemoveParams.json` | X |
| `v2/MarketplaceRemoveResponse.json` | X |
| `v2/MarketplaceUpgradeParams.json` | X |
| `v2/MarketplaceUpgradeResponse.json` | X |
| `v2/McpResourceReadParams.json` | U |
| `v2/McpResourceReadResponse.json` | U |
| `v2/McpServerEventStreamNotification.json` | U |
| `v2/McpServerOauthLoginCompletedNotification.json` | U |
| `v2/McpServerOauthLoginParams.json` | U |
| `v2/McpServerOauthLoginResponse.json` | U |
| `v2/McpServerRefreshResponse.json` | U |
| `v2/McpServerStatusUpdatedNotification.json` | U |
| `v2/McpServerToolCallParams.json` | R |
| `v2/McpServerToolCallResponse.json` | R |
| `v2/McpToolCallProgressNotification.json` | R |
| `v2/ModelListParams.json` | U |
| `v2/ModelListResponse.json` | U |
| `v2/ModelProviderCapabilitiesReadParams.json` | U |
| `v2/ModelProviderCapabilitiesReadResponse.json` | U |
| `v2/ModelProviderError.json` | U |
| `v2/ModelReroutedNotification.json` | R |
| `v2/ModelSafetyBufferingUpdatedNotification.json` | U |
| `v2/ModelVerificationNotification.json` | R |
| `v2/NullableGetAccountRateLimitsParams.json` | X |
| `v2/NullableGetAccountTokenUsageParams.json` | X |
| `v2/PermissionProfileListParams.json` | U |
| `v2/PermissionProfileListResponse.json` | U |
| `v2/PlanDeltaNotification.json` | U |
| `v2/PluginInstallParams.json` | X |
| `v2/PluginInstallResponse.json` | X |
| `v2/PluginInstalledParams.json` | X |
| `v2/PluginInstalledResponse.json` | X |
| `v2/PluginListParams.json` | X |
| `v2/PluginListResponse.json` | X |
| `v2/PluginReadParams.json` | X |
| `v2/PluginReadResponse.json` | X |
| `v2/PluginReconcileParams.json` | X |
| `v2/PluginReconcileResponse.json` | X |
| `v2/PluginShareCheckoutParams.json` | X |
| `v2/PluginShareCheckoutResponse.json` | X |
| `v2/PluginShareDeleteParams.json` | X |
| `v2/PluginShareDeleteResponse.json` | X |
| `v2/PluginShareListParams.json` | X |
| `v2/PluginShareListResponse.json` | X |
| `v2/PluginShareSaveParams.json` | X |
| `v2/PluginShareSaveResponse.json` | X |
| `v2/PluginShareUpdateTargetsParams.json` | X |
| `v2/PluginShareUpdateTargetsResponse.json` | X |
| `v2/PluginSkillReadParams.json` | X |
| `v2/PluginSkillReadResponse.json` | X |
| `v2/PluginUninstallParams.json` | X |
| `v2/PluginUninstallResponse.json` | X |
| `v2/ProcessExitedNotification.json` | R |
| `v2/ProcessOutputDeltaNotification.json` | R |
| `v2/ProjectChangedNotification.json` | X |
| `v2/RawResponseCompletedNotification.json` | R |
| `v2/RawResponseItemCompletedNotification.json` | R |
| `v2/ReasoningSummaryPartAddedNotification.json` | U |
| `v2/ReasoningSummaryTextDeltaNotification.json` | U |
| `v2/ReasoningTextDeltaNotification.json` | U |
| `v2/RemoteControlStatusChangedNotification.json` | U |
| `v2/ReviewStartParams.json` | R |
| `v2/ReviewStartResponse.json` | R |
| `v2/SendAddCreditsNudgeEmailParams.json` | X |
| `v2/SendAddCreditsNudgeEmailResponse.json` | X |
| `v2/ServerRequestResolvedNotification.json` | R |
| `v2/SkillsChangedNotification.json` | X |
| `v2/SkillsConfigWriteParams.json` | X |
| `v2/SkillsConfigWriteResponse.json` | X |
| `v2/SkillsExtraRootsSetParams.json` | X |
| `v2/SkillsExtraRootsSetResponse.json` | X |
| `v2/SkillsListParams.json` | X |
| `v2/SkillsListResponse.json` | X |
| `v2/StrictReviewRequiredNotification.json` | R |
| `v2/TerminalInteractionNotification.json` | R |
| `v2/ThreadApproveGuardianDeniedActionParams.json` | R |
| `v2/ThreadApproveGuardianDeniedActionResponse.json` | R |
| `v2/ThreadArchiveParams.json` | U |
| `v2/ThreadArchiveResponse.json` | U |
| `v2/ThreadArchivedNotification.json` | U |
| `v2/ThreadAttachmentAddParams.json` | R |
| `v2/ThreadAttachmentAddResponse.json` | U |
| `v2/ThreadAttachmentListParams.json` | U |
| `v2/ThreadAttachmentListResponse.json` | U |
| `v2/ThreadAttachmentOwnerListParams.json` | U |
| `v2/ThreadAttachmentOwnerListResponse.json` | U |
| `v2/ThreadAttachmentRemoveParams.json` | U |
| `v2/ThreadAttachmentRemoveResponse.json` | U |
| `v2/ThreadAttachmentUpdatedNotification.json` | U |
| `v2/ThreadClosedNotification.json` | U |
| `v2/ThreadCompactStartParams.json` | R |
| `v2/ThreadCompactStartResponse.json` | U |
| `v2/ThreadDeleteParams.json` | U |
| `v2/ThreadDeleteResponse.json` | U |
| `v2/ThreadDeletedNotification.json` | U |
| `v2/ThreadForkParams.json` | U |
| `v2/ThreadForkResponse.json` | U |
| `v2/ThreadGoalClearParams.json` | U |
| `v2/ThreadGoalClearResponse.json` | U |
| `v2/ThreadGoalClearedNotification.json` | U |
| `v2/ThreadGoalGetParams.json` | U |
| `v2/ThreadGoalGetResponse.json` | U |
| `v2/ThreadGoalSetParams.json` | R |
| `v2/ThreadGoalSetResponse.json` | U |
| `v2/ThreadGoalUpdatedNotification.json` | U |
| `v2/ThreadInjectItemsParams.json` | R |
| `v2/ThreadInjectItemsResponse.json` | U |
| `v2/ThreadItemsListParams.json` | R |
| `v2/ThreadItemsListResponse.json` | R |
| `v2/ThreadListParams.json` | U |
| `v2/ThreadListResponse.json` | U |
| `v2/ThreadLoadedListParams.json` | U |
| `v2/ThreadLoadedListResponse.json` | U |
| `v2/ThreadMetadataUpdateParams.json` | U |
| `v2/ThreadMetadataUpdateResponse.json` | U |
| `v2/ThreadNameUpdatedNotification.json` | U |
| `v2/ThreadPredictionUpdatedNotification.json` | U |
| `v2/ThreadProjectUpdatedNotification.json` | U |
| `v2/ThreadQueueChangedNotification.json` | U |
| `v2/ThreadReadParams.json` | R |
| `v2/ThreadReadResponse.json` | R |
| `v2/ThreadReadStateChangedNotification.json` | U |
| `v2/ThreadRealtimeClosedNotification.json` | U |
| `v2/ThreadRealtimeErrorNotification.json` | U |
| `v2/ThreadRealtimeItemAddedNotification.json` | U |
| `v2/ThreadRealtimeItemCompletedNotification.json` | U |
| `v2/ThreadRealtimeItemStartedNotification.json` | U |
| `v2/ThreadRealtimeItemTranscriptDeltaNotification.json` | U |
| `v2/ThreadRealtimeOutputAudioDeltaNotification.json` | U |
| `v2/ThreadRealtimeSdpNotification.json` | U |
| `v2/ThreadRealtimeStartedNotification.json` | U |
| `v2/ThreadRealtimeTranscriptDeltaNotification.json` | U |
| `v2/ThreadRealtimeTranscriptDoneNotification.json` | U |
| `v2/ThreadResumeParams.json` | R |
| `v2/ThreadResumeResponse.json` | U |
| `v2/ThreadRevertParams.json` | U |
| `v2/ThreadRevertResponse.json` | U |
| `v2/ThreadRevertedNotification.json` | U |
| `v2/ThreadSectionChangedNotification.json` | U |
| `v2/ThreadSectionCreateParams.json` | U |
| `v2/ThreadSectionCreateResponse.json` | U |
| `v2/ThreadSectionDeleteParams.json` | U |
| `v2/ThreadSectionDeleteResponse.json` | U |
| `v2/ThreadSectionListParams.json` | U |
| `v2/ThreadSectionListResponse.json` | U |
| `v2/ThreadSectionMoveParams.json` | U |
| `v2/ThreadSectionMoveResponse.json` | U |
| `v2/ThreadSectionUpdateParams.json` | U |
| `v2/ThreadSectionUpdateResponse.json` | U |
| `v2/ThreadSetNameParams.json` | U |
| `v2/ThreadSetNameResponse.json` | U |
| `v2/ThreadSettingsUpdatedNotification.json` | U |
| `v2/ThreadShellCommandParams.json` | R |
| `v2/ThreadShellCommandResponse.json` | R |
| `v2/ThreadStartParams.json` | R |
| `v2/ThreadStartResponse.json` | U |
| `v2/ThreadStartedNotification.json` | U |
| `v2/ThreadStatusChangedNotification.json` | R |
| `v2/ThreadTokenUsageUpdatedNotification.json` | R |
| `v2/ThreadTurnsListParams.json` | R |
| `v2/ThreadTurnsListResponse.json` | R |
| `v2/ThreadUnarchiveParams.json` | U |
| `v2/ThreadUnarchiveResponse.json` | U |
| `v2/ThreadUnarchivedNotification.json` | U |
| `v2/ThreadUnsubscribeParams.json` | U |
| `v2/ThreadUnsubscribeResponse.json` | U |
| `v2/TurnCompletedNotification.json` | R |
| `v2/TurnDiffUpdatedNotification.json` | U |
| `v2/TurnInterruptParams.json` | R |
| `v2/TurnInterruptResponse.json` | R |
| `v2/TurnModerationMetadataNotification.json` | U |
| `v2/TurnPlanUpdatedNotification.json` | U |
| `v2/TurnStartParams.json` | R |
| `v2/TurnStartResponse.json` | U |
| `v2/TurnStartedNotification.json` | R |
| `v2/TurnSteerParams.json` | R |
| `v2/TurnSteerResponse.json` | U |
| `v2/WarningNotification.json` | U |
| `v2/WindowsSandboxReadinessResponse.json` | X |
| `v2/WindowsSandboxSetupCompletedNotification.json` | X |
| `v2/WindowsSandboxSetupStartParams.json` | X |
| `v2/WindowsSandboxSetupStartResponse.json` | X |
| `v2/WindowsWorldWritableWarningNotification.json` | X |

## Residual gaps and severity

- **High importance / high confidence, applicability unproved:** alternate client execution paths exist in this saved export, including the explicitly unsandboxed thread shell. They are a coverage question for the existing mission, not a demonstrated escape or automatic MVP defect. Source: actual parameter roots above. ˢʳᶜ Fix: preserve route applicability/withholding unknown until the parent’s accepted-boundary assessment and any separately authorized native proof.
- **High importance / high confidence:** observation/status/resolution/review declarations do not establish actual attachment, direct delivery, bound release or every-route withholding. Source: inspected schemas, OPEN-PATHS and interface-inventory explicit proof limits. ˢʳᶜ Fix: retain those proof gates; no archival metadata replaces execution evidence.
- **Medium importance / high confidence:** saved/current naming and registration differences are real within the opened sources; their runtime significance remains unproved. Source: dynamicTools/collab item/approval-mode comparisons above. ˢʳᶜ Fix: bind future implementation/proof to actual host/version/effective configuration rather than mixing schemas and current docs.
- **Medium importance / high confidence:** configured model/effort labels do not prove actual reviewer execution identity; modelVerification is not generic attestation. Source: exact Thread/SubAgentActivity/ModelVerification descriptions. ˢʳᶜ Fix: retain identity evidence requirements for actual separately authorized reviews.
- **Explicit remaining unread surface:** U/X ledger and research exclusions above. Those sources cannot substantiate a new claim in this closure. No universally exhaustive internet/product/schema audit is claimed. Source: read ledger. ˢʳᶜ Fix: parent closes only material dependencies of its aggregate claims, leaving unrelated bodies excluded and stale primary claims explicitly unproved.
