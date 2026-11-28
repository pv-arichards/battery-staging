# Hooks docs: saved copies of the official pages

Fetched with `curl -sfL`, each answering HTTP 200: hooks.md and hooks-guide.md at 2026-11-02T06:56:06Z; best-practices through plugins-mods-reference at 2026-11-02T07:01:26Z; tools-reference, sub-agents and permission-modes at 2026-11-02T07:17:27Z (the related pages listed in https://code.claude.com/docs/llms.txt for hooks, checks and cost):

| File | Source | Bytes | SHA-256 |
|---|---|---|---|
| `hooks.md` | https://code.claude.com/docs/en/hooks.md | 284268 | 8e4d5d8c03b5a4cd0e6fe15cc8d71d782a5acc29cf738c584337d024ff1e4ca1 |
| `hooks-guide.md` | https://code.claude.com/docs/en/hooks-guide.md | 66413 | 22d4e4c5e593dd4d14f78f785691e9917d4eee811308c7197fa3aa8a18664fc4 |
| `best-practices.md` | https://code.claude.com/docs/en/best-practices.md | 52170 | fd4ff73e26f2d0f0a80ac0ca77b60760b4ae2c9d0d282070fa6e406804f98ddc |
| `goal.md` | https://code.claude.com/docs/en/goal.md | 15594 | 752950e95deef8812deeca3461208948591b5e982a6402b88eadf3bd6fc98456 |
| `features-overview.md` | https://code.claude.com/docs/en/features-overview.md | 29501 | 41ddb642f22cb4ae27db36bce20c87ff4145380450c410948d01efd77918fa5d |
| `costs.md` | https://code.claude.com/docs/en/costs.md | 46832 | 9dc47964e99b2d5ea3b0ae5c9f7a39661643a94caead7faace16fc77d1c1932f |
| `debug-your-config.md` | https://code.claude.com/docs/en/debug-your-config.md | 18483 | 8c01fd8ffb6206a20e851595c2ca0b09139cfa9716f155e084936a0fee5e96d8 |
| `plugins-mods-events.md` | https://code.claude.com/docs/en/plugins/mods/events.md | 37255 | 389cb2bae3d78cea39b4f2c5ee8f9d0596c0bc6b1f35622c4f27b875b2fd94bb |
| `plugins-mods-reference.md` | https://code.claude.com/docs/en/plugins/mods/reference.md | 47414 | 466d55e385a552f05bdd383b8234ddcdacfd079b933c437383e458ec38ac5bfc |
| `tools-reference.md` | https://code.claude.com/docs/en/tools-reference.md | 87860 | 9ae5dd8849a7fd22565136df6267aff95c0cbadb06afefb0fe48ccb727bdc72d |
| `sub-agents.md` | https://code.claude.com/docs/en/sub-agents.md | 116225 | 0fc7d550f8580d12fefae642c4c74b84889817cb3c9f41501c38093016448532 |
| `permission-modes.md` | https://code.claude.com/docs/en/permission-modes.md | 117524 | 15c45266ded0eb4aaf86b0da1561369981d7d435c44fd7245481ea25fbc06ca3 |

`2026-09-24/` holds the earlier copies (saved 2026-09-24, no record of their source). They are out of date: for example, the old `hooks.md` says a prompt hook uses "Haiku by default"; the live `hooks.md` says (line 583) "Defaults to the model Claude Code uses for" background functionality, linked to the costs page.

`../01-hooks-reference.md`, `../02-plugin-packaging.md` and `../03-phrasing-guidance.md` were written from the 2026-09-24 copies and have not been rechecked against these.

Refetch before relying on any detail: the docs change.
