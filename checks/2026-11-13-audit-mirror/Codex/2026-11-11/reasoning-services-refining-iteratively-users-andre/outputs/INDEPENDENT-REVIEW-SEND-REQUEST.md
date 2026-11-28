# Exact independent-review send request

Historical investigation/preparation record: retain its findings and dated receipts. Current policy and next action are in SPEC.md/TODO.md; current review outcome is INDEPENDENT-REVIEW-OUTCOME.md. Old pending questions or “this turn” test claims below are not current instructions or fresh checks. U62/U64/E01 and the used U74 grant supersede older status. No independent clearance is implied. ˢʳᶜ

**Status: blocked before execution. No model session started.**

Destination: Anthropic’s Claude service through the installed, signed-in Claude CLI (2.1.322). The elevated status-only check reports firstParty / claude.ai; the restricted check could not see the login. No credentials or account identifiers are included.

Review: one report-only JX workflow round; Sonnet/medium throughout; 40 helper-call ceiling and 4,000 target-line ceiling; one 158-line target, JURY-CONTROL-DRAFT.md. No repairs, settings/Git changes, installation or other provider trials. No reviewer receives the author audit reports.

The workflow’s helper-call ceiling is not an exact token, cost, elapsed-time or internal-retry ceiling. The skill reports historical average token use; this run’s use is unmeasured.

## Exact review data

- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/JURY-CONTROL-DRAFT.md` — 21290 bytes; SHA-256 `a0b706484bf31d141d43b3787dca6efcf0c70813497da254075b6f24e0514db8`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/REQUESTS.md` — 25653 bytes; SHA-256 `81c05b0843d8cd341adf9606c43367c327d4d57fd9c2d14aad4a0c217642d7cd`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/SPEC.md` — 67841 bytes; SHA-256 `7d7bb3b05f69eae3ddbe99f5d4e7307e3d855d6eb9804e61760839fc80823bec`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/CONSTRAINTS.md` — 7512 bytes; SHA-256 `eac3cd452d23b55ac9f17727dc0302af140f354d0a4d52ff9f2e885204f6376d`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/TODO.md` — 51367 bytes; SHA-256 `fa9c8a4c9e95b88c7254eae0a6cb7ff672a74a84b97b54165baf0656a051f9cd`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/CLIENT-DIRECTIONS.md` — 6943 bytes; SHA-256 `02a6fa48c29ecd5305003a2b4d77d390ab10ba4ccb9127999111e1d2c370b451`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/AGENT-WORK-CONTRACT.md` — 8871 bytes; SHA-256 `ade6e0f5a36beb3863d3a92de8edc1a1689f4f87acb5f6a67922e0ae551368e1`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/FAILURE-BRANCHES.md` — 15350 bytes; SHA-256 `c7995385f5eda57343a041af5f71e82e98208174089c718dc5d36914b75862fe`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/DIAGNOSE-BEFORE-REPLACE.md` — 7563 bytes; SHA-256 `03bbee341029c59cd9ab4bf3ff7c1e738cacf6afb95829ea4b058066267853b8`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/RESEARCH-AND-INTERVIEW-MAP.md` — 13774 bytes; SHA-256 `da749711dfdb1ceb3a55105a057d40a32fe1a2e381436439abfc36bf60f4cd5e`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/outputs/RECOVERY-DIAGNOSIS.md` — 12818 bytes; SHA-256 `60188d69f5d2eed48751194583207f551fc67027ad3c84f6c0913f4549ce7957`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/related-jury-policy-selection-source.json` — 202 bytes; SHA-256 `3dcf536c3f7d5a4ebebf7ba8658fc5df4d1f8bf35abf242d2e4b2309d429ff2d`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/request-source.json` — 26025 bytes; SHA-256 `96558b3ada9adb0c1afd902de6582ec9369fc01eb008779742bdd3aa9cbdd28a`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/diagnostic-proof-selection-source.json` — 134 bytes; SHA-256 `088fe5c162073425a02bee78a176a3683bac939f41433f2b81d0357af705038a`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/model-variety-selection-source.json` — 134 bytes; SHA-256 `12c892ef41fdbed8622fd0da3e807ed3f263bddcbeb78d4a33cc1d490abec29b`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/recovery-diagnostic-evidence.json` — 15770 bytes; SHA-256 `9bd130d103c5219dc6e6ef721af063d67fb0e12235bf48aac8d201a8b94578be`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/recovery-diagnostic-negative-controls.json` — 459 bytes; SHA-256 `897606407c5217f26115cdcb114183666264a4ba56e44851fa9dc8f489151f94`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/copilot-route-checks.json` — 2758 bytes; SHA-256 `138276b2e3f9cec5b519e16854c1e32b1115157a6b6e173fefdc5271ce3afdfb`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/codex-instruction-size-check.json` — 714 bytes; SHA-256 `bc0bd1f029faf7ac3f77fa0637aa77a35403224df0f17bc76b7504ef1857bd99`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/check-document-package.py` — 3260 bytes; SHA-256 `05be00be45b1c1f74faf5b82fb46d9dee6bf61f11e6c616976845bb0f7ca0fac`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/check-diagnostic-proof-flow.py` — 1994 bytes; SHA-256 `3fd4decad103b52914e2c584d8e3ec0a684624893700e2728de0921e06039975`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/inspect-recovery-evidence.py` — 9875 bytes; SHA-256 `60eef6c85a4845a83f7e8461a6b8a86e7f4438c7ba7666271deb1f22b9dc989a`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/reasoning-services-refining-iteratively-users-andre/work/check-recovery-evidence-guards.py` — 3060 bytes; SHA-256 `3815ed93ffc11e14ca1a68a3b343ea69a15190f5a0dfbaa37a4e9e703331951a`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/jury-planning-recovery/outputs/CONDITIONAL-RULES-AND-QUESTIONS.md` — 15721 bytes; SHA-256 `f8ea94a27a2dcc3cf12dfc7c111c6996efcc6b49503c2471bd10c1457f2f9f5f`.
- `/Users/andre.richardson/Documents/Codex/2026-11-11/jury-planning-recovery/outputs/ACCEPTED-POLICY-CHOICES.md` — 2512 bytes; SHA-256 `3595cbb4b8e87f37d5e71236620c49e5ab04f07289febebf43efb9318ae3e16f`.
- `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/skill-packages/supermatt-jury/skills/jury/SKILL.md` — 11945 bytes; SHA-256 `91b53c4fa2132796b44c2772cccc2d21c4bc720e600f1203cc7faae1c8f3c4b6`.
- `/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/skill-packages/supermatt-jury/references/harnesses.md` — 5412 bytes; SHA-256 `b1d48a7a97b5dcd10e01bc33fbbb970cfab50523cf83268083e1e5cf6f4e0541`.

## Exact common rules and skill bodies

- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/AGENTS.md` — 38002 bytes; SHA-256 `4b4bbcd37b5c7988a3907fc85ea8d5fbcf2f4b42ff00632dbbc8fcda0a14d323`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/agents/2026-11-11-client-directions.md` — 6943 bytes; SHA-256 `02a6fa48c29ecd5305003a2b4d77d390ab10ba4ccb9127999111e1d2c370b451`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/docs/agents/agent-help-work-contract.md` — 8872 bytes; SHA-256 `f174aff1d37e7e4914a61fa8afb7d8a09de4a8818844b4ca0ba6bb26b3afbdcb`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/spec-driven-development/SKILL.md` — 13099 bytes; SHA-256 `b9d05b4259c14550bbffbaafd8201492129926d37ede716db352c6e4f91b404d`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/context-engineering/SKILL.md` — 15514 bytes; SHA-256 `5ee2929d3aded01587aa24fc9907693c8820f87f807ea0c52a263af718b62d0b`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/constraint-driven-development/SKILL.md` — 22216 bytes; SHA-256 `5a690018d415fa972d1ecc85aed943a4f86b0d3c2305eea84f286ff391422008`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/doubt-driven-development/SKILL.md` — 16753 bytes; SHA-256 `7a7d53d9d2b93ca7af8d882718753dc7887716f143e7937ecbc381f26416bda7`.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/wayfinder/SKILL.md` — 12408 bytes; SHA-256 `0c9fa96791aebf3b7d654cf35c6aadde97d81f57c17b07d13b27c14d9c46561f`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/planning-and-task-breakdown/SKILL.md` — 10564 bytes; SHA-256 `ed0f90cc5951ddd4bcab7f871f64efec93a49af9279ef93bc470da77ad8da3f7`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/incremental-implementation/SKILL.md` — 9629 bytes; SHA-256 `df66536610071727feae1ca95f3c391c248ad828041750ccd3699cce763aa00b`.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/sequential-thinking/SKILL.md` — 7477 bytes; SHA-256 `6fd918ff1fc8eb8685a09a186855cb5d26d90402eeecd9ffd2a0bbe6d387768e`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/performance-optimization/SKILL.md` — 16783 bytes; SHA-256 `82af71540457cf853893685211f64509cd1e781c0de09d0186f16960f2d6eeba`.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/karpathy-guidelines/SKILL.md` — 2518 bytes; SHA-256 `6e22cc54cb02a5e98ae42d06d9d7292db0c1b43894831b32879beb0166b2aea7`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/code-simplification/SKILL.md` — 13719 bytes; SHA-256 `e13b433345e6bf425c3625442ac1b3507b371c18d7ea3e3db822da7a7f742a29`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/interview-me/SKILL.md` — 15080 bytes; SHA-256 `ace4b675999bb504593d572e0f73f3d7e803ad6fddf318445598c82c11939db2`.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/grilling/SKILL.md` — 1888 bytes; SHA-256 `5ba5727ce698e1e35bb85683ef0a534caa48a2cb9059f51a9b40642a87772e85`.
- `/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/.claude/skills/source-driven-development/SKILL.md` — 10104 bytes; SHA-256 `df38a852658679a67c7a9e4840160570c95094a13a63307e834045ddbf8aa287`.
- `/Users/andre.richardson/Desktop/ajcode/obsidian/jackson-dev/agentic/global/.agents/skills/reasoning-guide/SKILL.md` — 5935 bytes; SHA-256 `4e078a2d0d27303f64e63b6b07ace100da4f2f332af5f22fe1860d8e373c02ef`.
- `/Users/andre.richardson/.codex/plugins/cache/openai-curated-remote/codex-engineering-guardrails/1.1.1/skills/code-verification/SKILL.md` — 8063 bytes; SHA-256 `4aab85003f547ac6e1ee12e3ceb3f89d5744af56f3b22a3643e545007474fc87`.
- `/Users/andre.richardson/.codex/plugins/cache/openai-curated-remote/codex-engineering-guardrails/1.1.1/skills/code-verification/references/verification-matrix.md` — 6433 bytes; SHA-256 `81c8db337f17078a3985875822508cdc24ed568824fe3d9ddeb4ab0cb8cc5675`.

The launch prompt, workflow arguments and common helper instructions are prepared beside this request. They contain the same sources and data boundaries; actual tool/model/source coverage will be checked before accepting any result.

## Why approval is needed

Automatic approval review rejected the launch because the sensitive payload and external destination were not specifically approved. This request names both. No rerun or substitute destination is authorized by preparing it.

Source-driven-development: detected actual CLI version and checked official Workflow/subagent documentation before selecting launch flags. Doubt-driven-development: artifact and contract are prepared separately from author conclusions; fresh review is not yet executed. Reasoning-guide: this is an execution request, so no additional reasoning-service call is justified.

Sources: https://code.claude.com/docs/en/workflows ; https://code.claude.com/docs/en/sub-agents#write-subagent-files ; Battery jx-audit-tree-shake/reference/inputs.md.
