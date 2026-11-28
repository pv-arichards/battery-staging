# Reasoning access — 2026-11-13

Read-only diagnosis prompted by Jackson's “how do we resolve your inability of access”. No settings changed, login performed, server restarted, service analysis sent or provider contacted.

## Observations

- Current exposed tool inventory lacks structured-reflection, decision-matrix, context-switcher, graph-of-thought and devils-advocate analysis methods. Formal-logic namespace is exposed. Source: ALL_TOOLS inspection this turn. ˢʳᶜ
- User config lists `reasoning-services@reasoning-services-marketplace` enabled. Source: parsed selected entry in `/Users/andre.richardson/.codex/config.toml`; credentials were not read or printed. ˢʳᶜ
- Installed 2.4.0 `.mcp.json` declares ten reasoning.services HTTP endpoints. Source: `/Users/andre.richardson/.codex/plugins/cache/reasoning-services-marketplace/reasoning-services/2.4.0/.mcp.json`. ˢʳᶜ
- Actual `codex mcp list` lists all ten as enabled, Auth Unknown. It emitted a PATH-alias permission warning but returned exit 0. This is configuration visibility, not a successful connection or proof of expired credentials. ˢʳᶜ
- Existing compatibility owner's SERVICE-TEST-2026-11-11.md records successful tool responses from eight services, with iterative-refinement save failures and a sequential run-association issue. FAILURE-DIAGNOSIS-2026-11-11.md narrows sequential serial behavior and retains unresolved iterative persistence. These are historical attributed receipts, not current retests. Both reports read in full. ˢʳᶜ

## Resolution path and limits

OpenAI documentation says the desktop MCP-server settings show enabled/authentication state, offer Authenticate when required, and provide Restart after configuration. Source: https://learn.chatgpt.com/docs/extend/mcp?surface=app, “Configure in the ChatGPT desktop app”. ˢʳᶜ

Missing runtime exposure despite enabled configuration is established; why this session lacks the tools is not. ⁱⁿᶠ Fix: inspect the affected servers' app connection statuses first; authenticate only if requested by that status, or use the supported Restart control, then rediscover tools. Capture any exact initialization/connection error if exposure remains absent rather than reinstalling blindly.

After exposure returns, verify one bounded synthetic operation and retrieval under applicable approval before using real strategy material. Do not equate restored access with solved sequential isolation or iterative persistence. The next needed evidence is the app's live server status, not another skill installation or broader filesystem permission.
