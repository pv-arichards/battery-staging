# 02 — Plugin packaging (hooks + skills) and installing in Claude Desktop Cowork

Research date: 2026-09-24. Source: official Anthropic docs only, fetched that day. Every item has a short verbatim quote and its URL/section.
Key to source abbreviations:
- **[PL]** https://code.claude.com/docs/en/plugins.md (Create plugins)
- **[REF]** https://code.claude.com/docs/en/plugins-reference.md (Plugins reference)
- **[MKT]** https://code.claude.com/docs/en/plugin-marketplaces.md
- **[SK]** https://code.claude.com/docs/en/skills.md
- **[HK]** https://code.claude.com/docs/en/hooks.md
- **[CW-PL]** https://claude.com/docs/cowork/guide/plugins (Install plugins, Cowork)
- **[CW-OV]** https://claude.com/docs/cowork/overview.md
- **[PO]** https://claude.com/docs/plugins/overview
- **[3P]** https://claude.com/docs/cowork/3p/extensions (redirects to /docs/third-party/claude-desktop/extensions.md). Written for Claude Desktop on third-party (3P) inference, but says 3P "supports the same extensibility model as standard Claude Desktop"
- **[SUP-USE]** https://support.claude.com/en/articles/13837440-use-plugins-in-claude
- **[SUP-ORG]** https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization
- **[SUP-ARCH]** https://support.claude.com/en/articles/14479288-claude-cowork-architecture-overview
- **[GOV]** https://claude.com/docs/government/config/plugins-and-connectors.md and /docs/government/desktop/plugins.md. These apply to **Claude for Government only**. Used below only where no other doc covers the point, and marked GOV.

---

## 1. Build spec: layout, manifest, hooks, skills, scripts

### 1.1 Directory layout (target for our plugin)

```text
my-plugin/                       <- plugin root (zip THIS folder's contents, or the folder itself)
├── .claude-plugin/
│   └── plugin.json              <- only file allowed in here
├── hooks/
│   └── hooks.json
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       └── (reference files, scripts/ optional)
├── scripts/                     <- hook scripts (NOT bin/)
│   └── my-hook.sh  (chmod +x)
└── README.md
```

- Only the manifest goes in `.claude-plugin/`. "Only `plugin.json` goes inside `.claude-plugin/`. All other directories must be at the plugin root level." — [PL] "Plugin structure overview" (Warning)
- `hooks/`: "Event handlers in `hooks.json`" (Location: Plugin root) — [PL] "Plugin structure overview" table
- `skills/`: "Skills as `<name>/SKILL.md` directories" — [PL] same table
- `scripts/` is the documented home for hook scripts: "`scripts/                 # Hook and utility scripts`" — [REF] "Standard plugin layout"
- **No top-level `bin/`** if the plugin will ever go through claude.ai org settings: "claude.ai rejects a plugin that has one, whether the plugin arrives by marketplace sync or by direct upload" and "Keep executables in another directory, such as `scripts/`" — [MKT] "Keep executables out of the top-level bin directory"
- A plugin-root `CLAUDE.md` does nothing: "A `CLAUDE.md` file at the plugin root is not loaded as project context." — [REF] "Standard plugin layout"
- No `../` paths: "Claude Code doesn't let a plugin reference files outside its own directory." — [REF] "Path traversal limitations"
- Use forward slashes: "rejects a component path that contains a backslash anywhere in it" (macOS/Linux) — [REF] "Path traversal limitations"
- Symlinks: only ones that point inside the plugin are kept when a plugin is loaded from a local path: "only symlinks that resolve within the plugin's own directory are preserved" — [REF] "Share files within a marketplace with symlinks"

### 1.2 `.claude-plugin/plugin.json`

- Technically optional in Claude Code: "The manifest is optional. If omitted, Claude Code auto-discovers components in default locations" — [REF] "Plugin manifest schema"
- **But required for Desktop org-plugins:** "`.claude-plugin/plugin.json` | **Required.** ... Directories without this file are ignored." — [3P] "Plugin structure". Include it.
- Required field: "If you include a manifest, `name` is the only required field." — [REF] "Required fields"
  - `name`: "Unique identifier in kebab-case, with no spaces, control characters, or bidirectional-formatting characters" — [REF] "Required fields"
  - `name` is also the skill namespace: "Skills are prefixed with this (e.g., `/my-first-plugin:hello`)" — [PL] Quickstart field table
- Optional metadata fields (exact names), all from [REF] "Metadata fields": `$schema`, `displayName`, `version`, `description`, `author` (object: `name`, `email`, `url`), `homepage`, `repository`, `license`, `keywords` (array), `metadata` (object), `defaultEnabled` (boolean, "Defaults to `true`").
- Optional component-path fields, from [REF] "Component path fields": `skills`, `commands`, `agents`, `workflows`, `hooks` ("string|array|object ... Hook config paths or inline config"), `mcpServers`, `outputStyles`, `lspServers`, `experimental.{themes,monitors,evals}`, `userConfig`, `channels`, `dependencies`.
  - Leave `hooks` and `skills` **out** of the manifest when you use the default `hooks/hooks.json` and `skills/`. They are auto-discovered: "Skills and commands are automatically discovered when the plugin is installed." — [REF] "Skills"
  - Paths must be relative: "All paths must be relative to the plugin root and start with `./`" — [REF] "Path behavior rules"
- Wrong types break loading: "a `keywords` value that is a string instead of an array is a load error" — [REF] "Unrecognized fields". Unknown keys are only warnings.
- Encoding: before v2.1.246 a UTF-8 BOM caused "a corrupt manifest file" error — [REF] "Example error messages". Save as UTF-8 **without BOM**.
- Desktop-only extra key (org-plugins directory path only): `"installationPreference": "required" | "auto_install" | "available"` — [3P] "Auto-installing organization plugins"
- Stricter GOV rules (for portability, not required for standard Cowork): "It has two required keys. `name` ... `version` is 1 to 64 characters." — [GOV] "What a plugin archive can contain". **Recommendation: always include `version`.**

Minimal manifest to use:
```json
{
  "name": "my-plugin",
  "version": "0.1.0",
  "description": "…",
  "author": { "name": "…" }
}
```

### 1.3 `hooks/hooks.json`: location and format

- Location: "`hooks/hooks.json` in plugin root, or inline in plugin.json" — [REF] "Hooks"
- **Yes, it is wrapped in a top-level `{"hooks": {...}}` object.** The doc example starts `{ "hooks": { "PostToolUse": [ ... ] } }` — [REF] "Hooks", "Hook configuration". The migration guide says to "Copy the `hooks` object from your `.claude/settings.json` ... since the format is the same" and shows the same wrapper — [PL] "Migrate hooks"
- Optional `$schema` key: "`hooks/hooks.json` can carry a top-level `$schema` key ... Claude Code ignores the key at load time." — [REF] "Hooks"
- Structure: event name → array of `{ "matcher": "...", "hooks": [ { "type": "command", "command": "..." } ] }` — [REF] "Hooks" example
- Event names are case-sensitive: "`PostToolUse`, not `postToolUse`" — [REF] "Hook troubleshooting"
- Hook types: "`command` ... `http` ... `mcp_tool` ... `prompt` ... `agent`" — [REF] "Hook types"
- Supported events: the same list as user hooks ("Plugin hooks respond to the same lifecycle events as user-defined hooks"), including `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, `PreCompact`, `SessionEnd` and others — [REF] "Hooks" event table
- Invalid JSON means the hooks are dropped but the plugin still loads: "Until you do, a session loads the plugin without the hooks in that file." — [MKT] "Read the validation results"

Template:
```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [ { "type": "command", "command": "\"${CLAUDE_PLUGIN_ROOT}\"/scripts/my-hook.sh" } ] }
    ]
  }
}
```
Exec-form alternative (no shell quoting needed): `{"type":"command","command":"bash","args":["${CLAUDE_PLUGIN_ROOT}/scripts/my-hook.sh"]}` — [HK] "Exec form and shell form"

### 1.4 `${CLAUDE_PLUGIN_ROOT}` and related variables

- "`${CLAUDE_PLUGIN_ROOT}` | Absolute path to the plugin's installation directory" — [REF] "Environment variables"
- "`${CLAUDE_PLUGIN_DATA}` | Persistent directory that survives plugin updates" (resolves to `~/.claude/plugins/data/{id}/`) — [REF] "Environment variables", "Persistent data directory"
- Hooks can read these both as placeholders and as env vars: "All three are exported as environment variables to hook processes" — [REF] "Environment variables". They are **not** set for Bash-tool commands Claude runs.
- Placeholders are replaced in hook commands: "Hook and monitor commands | Anywhere the placeholder appears" — [REF] same table
- Quoting: "In shell-form hooks and monitor commands, wrap the variables in double quotes" — [REF] "Environment variables"
- Shell used for shell form: "`sh -c` on macOS and Linux" — [HK] "Exec form and shell form"
- Do not store state in the plugin root: "For a copied plugin, `${CLAUDE_PLUGIN_ROOT}` changes when the plugin updates ... don't write state there." — [REF] "Environment variables". Use `${CLAUDE_PLUGIN_DATA}`.
- Skill content can also use it: "In a plugin skill, Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}` and `${CLAUDE_PLUGIN_DATA}`" — [SK] "Available string substitutions"

### 1.5 Executable bit and shebang

- "Hooks not firing | Script not executable | Run `chmod +x script.sh`" — [REF] "Common issues"
- Checklist: "Check the script is executable ... Verify the shebang line: First line should be `#!/bin/bash` or `#!/usr/bin/env bash` ... Test the script manually" — [REF] "Hook troubleshooting"
- Build rule: `chmod +x scripts/*.sh`, add a shebang, **and** make sure the zip tool keeps Unix permissions (see Unknowns U4). A safer choice is exec form with an explicit interpreter (`"command":"bash","args":[...]`), which does not depend on the +x bit (this is an inference from [HK] exec-form semantics, not a documented guarantee).

### 1.6 `skills/` layout and frontmatter

- "Each skill is a folder containing a `SKILL.md` file. The folder name becomes the skill name, prefixed with the plugin's namespace" — [PL] Quickstart "Add a skill"
- Frontmatter must begin on line 1: "Claude Code reads the frontmatter only when the opening `---` is the file's first line." — [SK] "Frontmatter reference"
- "All fields are optional. Only `description` is recommended" — [SK] "Frontmatter reference"
- `disable-model-invocation`: "Set to `true` to prevent Claude from automatically loading this skill. Use for workflows you want to trigger manually with `/name`." Default `false` — [SK] table. It also removes the description from context: "Description not in context, full skill loads when you invoke" — [SK] "Control who invokes a skill"
- `user-invocable: false` does the reverse: "Only Claude can invoke the skill." — [SK] "Control who invokes a skill"
- `hooks` (frontmatter): "Hooks that Claude Code registers when the skill is invoked and keeps running for the rest of the session." — [SK] table. Same format as settings hooks, with a `once: true` option — [HK] "Hooks in skills and agents"
- Other fields: `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `paths`, `shell`, `metadata`, `license`, `compatibility` — [SK] table
- Description cap: "truncated at 1,536 characters in the skill listing" — [SK] table
- In a plugin, `name` changes the command: "`my-plugin/skills/review/SKILL.md` with `name: fancy` becomes `/my-plugin:fancy`" — [SK] "How a skill gets its command name"
- **Cowork `!` injections do not run:** "In a Cowork session on your desktop ... Claude Code replaces every `!` command line with the `disableSkillShellExecution` placeholder, as it does for every skill you supply there." — [SK] "How Claude Code handles the body of a synced skill"
- **Warning about upload paths:** a standalone claude.ai skill upload allows only "`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`" and fails on other keys — [SK] "Using skill frontmatter outside Claude Code". Plugin skills are listed as allowing "Every field in the table above". Whether Cowork's **plugin** upload applies the strict six-field check is not stated (see U3).

---

## 2. Installing a custom plugin in Cowork

### 2.1 Personal install (your own Desktop)
- Path: "Open **Customize** in the sidebar, then **Plugins**." — [CW-PL] "Install a plugin". [SUP-USE] adds: "In Cowork, open the "Cowork" tab first, then open **Customize**."
- From a file: "To install from a file instead, select the upload option on the Plugins page and select the plugin package." — [CW-PL]. And: "You can also upload a custom plugin file if you built one yourself." — [SUP-USE] "Install a plugin"
- The file format for a personal upload is **not named** in the standard Cowork docs. Hints: org admin upload is "a valid .zip under 50 MB" — [SUP-ORG]; GOV personal upload: "select **Add**, then **Upload plugin**, and choose the plugin's `.zip` file" — [GOV] desktop/plugins. **Build a `.zip`.**
- Zip wrapper folder (GOV only): "A zip that wraps everything in one top folder ... works" — [GOV] "What a plugin archive can contain"
- Other options: "Create with Claude" (GOV desktop/plugins), or a Git marketplace: "select **Add marketplace** and enter the repository's URL" — [CW-PL] "Use a Git repository as a marketplace". [SUP-USE] gives the UI as: "In the **Personal plugins** section, click the "+" button, then select "Add marketplace.""
- Storage: "On Claude Desktop and in Cowork, plugins you add yourself are saved locally to your computer." — [SUP-USE]
- Limits: "Plugin package size (uncompressed) | 200 MB", "Files per plugin package | 5,000" — [CW-PL] "Limits"
- Cowork does **not** read `~/.claude`: "doesn't read the Claude Code CLI's `~/.claude` directory on your machine. To use a skill or plugin that exists only in `~/.claude`, add it in **Customize**." — [CW-OV]
- Scanning (Enterprise): "plugins are checked for malicious content when they're installed or updated" — [SUP-USE]

### 2.2 Is there a separate step to enable hooks?
- No hook-specific opt-in is documented. After install: "Open the installed plugin to see its skills, connectors, agents, and hooks. Enable or disable individual components as needed." — [CW-PL] step "Review components". Also "connectors and hooks have their own pages" — [CW-PL]
- The plugin as a whole is on by default unless `defaultEnabled: false` — [REF] "Default enablement"
- Plugins shared by a colleague arrive "grayed out until they enable it" — [SUP-USE] "Share a plugin"
- Hooks have no effect in chat: "Hooks and sub-agents run in Cowork and Claude Code, so they appear grayed out in chat." — [SUP-USE]. The 3P doc disagrees, see §3 and U1.

### 2.3 Org and admin restrictions
- "`disableAllHooks` turns them off, and `allowManagedHooksOnly` keeps only the hooks those managed settings define." (Claude Code managed settings deployed on the device govern Desktop plugin hooks) — [3P] "Plugin hooks"
- User-level `disableAllHooks` exists too; it "can't disable managed hooks" — [HK] "Disable or remove hooks"
- `userPluginUploadsEnabled` = false: "Users cannot upload plugin files or create plugins with Claude" — [3P] "Controlling user extensions"
- `userPluginMarketplacesEnabled` = false: "Users cannot add plugin marketplaces of their own" — [3P] same table
- Required org plugins: "Required plugins install automatically ... you can't remove them." — [CW-PL]
- Org upload rejects a top-level `bin/` — [MKT] (see §1.1)
- `disableSkillShellExecution` can be forced in managed settings — [SK] "Inject dynamic context"
- Org admin upload: "Click "Add," then select "Upload a plugin."" and "If you upload a plugin with the same name as an existing one, it overwrites the previous version automatically." — [SUP-ORG]

---

## 3. What runs where

| Surface | Skills | Hooks | Source |
|---|---|---|---|
| Cowork | yes | yes | "Cowork sessions run hooks from marketplace plugins, from plugins in the `org-plugins/` directory, and from plugins users add themselves." — [3P] "Plugin hooks" |
| Chat (web / Desktop Chat tab) | yes | **conflicting docs** | [SUP-USE]: hooks "appear grayed out in chat". [3P]: "Chat conversations run hooks from the same plugins as Cowork sessions, on Claude Desktop 1.52386.0 or later." [CW-PL]: plugins "aren't used in Chat." |
| Claude Code (Desktop Code tab / CLI) | yes | yes, with source limits | "Code sessions run hooks from marketplace plugins ... Hooks from plugins in the `org-plugins/` directory do not run in Code sessions." — [3P]. Account-synced plugins load as `<name>@synced`, with "its skills, agents, hooks, MCP servers, and LSP servers all load" — [REF] "Plugins synced from claude.ai" |

- In the terminal CLI, a synced plugin "runs in full on your computer, including its skills, sub-agents, hooks, and MCP servers." — [SUP-USE] "Use plugins in Claude Code"
- Cowork gets synced plugins inside its own environment: "In Cowork and cloud sessions, Claude Code downloads them into the session's own environment when the session starts." — [REF] "Plugins synced from claude.ai"

### Runtime location (Mac or VM?): partly unknown
- Cowork has two modes. "Cowork sessions run in the cloud by default: the agent loop and code execution run on Anthropic's servers" and "Local execution remains available for existing desktop deployments" — [SUP-ARCH] "Where Claude Cowork runs"
- Local mode splits the work in two: "The agent loop runs natively on the device. This includes Claude's conversation handling, file reads and writes in connected folders, web fetches, and local plugin MCP servers." and "Shell commands and any code Claude writes execute inside a dedicated Linux VM" — [SUP-ARCH] "Local session architecture"
- [PO] also says "In Cowork, Claude runs inside an isolated virtual machine environment"
- **No doc says whether a plugin `command` hook runs on the macOS host (next to the agent loop) or inside the Linux VM.** Only GOV states "its hooks run on your machine" ([GOV] desktop/plugins), and that is Claude for Government only. See U2.
- Cloud mode: hooks would run in the "isolated, temporary sandbox on Anthropic-managed infrastructure" (inferred from [SUP-ARCH], not stated for hooks).
- Tools available (python3, jq): **no doc lists the tools in the hook runtime.** Docs only warn: "Users installing your plugin must have the language server binary installed on their machine" (LSP context, [PL]). The docs' own examples use `jq` ([PL] "Migrate hooks"), but they do not promise it is installed.
- Shell: shell form uses "`sh -c` on macOS and Linux" — [HK]. Write POSIX-sh-safe commands, or call `bash` explicitly.
- Observation from this Cowork session's VM on 2026-09-24 (a check I ran here, **not documentation**): Ubuntu 22.04 aarch64, with `/usr/bin/bash`, `python3` 3.10.12, `jq`, `node`, `git` all present. Installed plugins were mounted at `mnt/.remote-plugins/plugin_<id>/`. The host temp path contained `claude-hostloop-plugins`, which *suggests* host-side plugin loading. Treat all of this as unverified.
- Hook-count and event limits specific to Cowork: **none documented.** One Cowork-specific behavior: "A `UserPromptSubmit` hook that blocks a prompt stops that turn and shows the hook's reason to the user." The title-generation request "does not pass through plugin hooks" — [3P] "Plugin hooks"
- Past bug worth knowing: "Fixed plugin hooks silently doing nothing on Windows." — https://claude.com/docs/cowork/changelog.md

---

## 4. Validation and testing

- `claude plugin validate <path>`: "Check a plugin or a marketplace for syntax and schema errors before publishing." Exit codes: "0 when validation passes, 1 when it fails, and 2 when the validation run itself fails" — [REF] "plugin validate"
  - What it checks: "`plugin.json`, `hooks/hooks.json`, and the `skills`, `agents`, and `commands` directories at the plugin root" — [MKT] "Pick the directory to name"
  - `--strict`: "Treat warnings as errors"; `--json` gives a machine-readable report — [REF]
  - Inside a session: "`/plugin validate <path>` runs the same checks inline." — [REF]
  - It does **not** follow symlinks — [MKT] "Check files behind symlinks"
- Local load test (CLI): "`claude --plugin-dir ./my-plugin`" and "The flag also accepts a `.zip` archive of the plugin directory." — [PL] "Test your plugins locally". **Use this to test the exact zip before uploading to Cowork.**
- Reload after edits: "run `/reload-plugins` to pick up the updates without restarting. This reloads plugins, skills, agents, hooks" — [PL]
- Hook testing: "Trigger the event each hook matches ... Claude Code records which hooks matched, their exit codes, and their output in the debug log" — [PL]. Log location: "`claude --debug-file <path>` ... or ... `~/.claude/debug/<session-id>.txt`"; for more detail use `CLAUDE_CODE_DEBUG_LOG_LEVEL=verbose` — [HK] "Debug hooks"
- `/hooks` menu shows plugin hooks labeled "`Plugin Hooks`: from a plugin's `hooks/hooks.json`" — [HK] "The `/hooks` menu"
- `claude --debug` shows "Skill, agent, and hook registration" — [REF] "Debugging commands"
- Behavioral evals: `claude plugin eval` — [PL] "Test your plugins locally"
- Scaffold: `claude plugin init my-tool` — [PL] "Develop a plugin in your skills directory"
- Cowork has no documented validator. The Cowork-side check is: after install, open the plugin, then look at the Hooks page ([CW-PL]).

---

## 5. Versioning and updating

- Claude Code: "Claude Code uses the plugin's version as the cache key that determines whether an update is available." — [REF] "Version management"
- If you set `version`: "Users get updates only when you bump this field. Pushing new commits without bumping it has no effect" — [REF] version table. Use semver: "bump MAJOR for breaking changes, MINOR for new features, PATCH for bug fixes" — [REF]
- Resolution order: plugin.json `version` → marketplace entry `version` → git SHA → archive SHA-256 → `unknown` — [REF] "Version management"
- A plugin loaded in place from a local marketplace directory picks up edits without a version bump: "your edits to the source directory take effect at the next session start or `/reload-plugins`. You don't need a version bump." — [REF] "Plugin caching and file resolution"
- Cowork marketplace plugins: "Cowork checks for plugin updates from the marketplace they came from. If you've edited a plugin's files locally, Cowork detects the change and warns you before an update would overwrite it." Marketplace refresh: "Click **Update** on a marketplace" — [CW-PL] "Update and remove plugins"
- Cowork uploaded-file plugins: **no documented update flow for a personal upload.** Org upload: "To update a plugin, upload a new ZIP file with the same plugin name. The new version overwrites the existing one automatically." — [SUP-ORG]. GOV says the same: "Uploading an archive whose name matches a plugin you already added replaces that plugin, whatever the two versions say." Likely the same for personal uploads, but unverified.
- Uninstall: "open it under **Customize → Plugins** and click **Uninstall**" — [CW-PL]
- Org-plugins directory (MDM path): bump `version.json` `{"version": "1.2.3"}`; "Any string change triggers re-sync" — [3P] "Plugin structure"
- When updates take effect: "Changes take effect on each member's next session or plugin refresh." — [SUP-ORG] troubleshooting
- Mid-session updates: hooks keep the old path until "`/reload-plugins`" — [REF] "Environment variables"

---

## Ambiguities and unknowns (not answered by the docs)

- **U1. Hooks in Chat.** [SUP-USE] says hooks are "grayed out in chat". [3P] says Chat runs them on Desktop ≥1.52386.0, and the changelog says "Changed hooks from organization plugins to also run in Chat". [CW-PL] says plugins "aren't used in Chat." Current behavior for a *user-uploaded* plugin in Chat on standard (non-3P) Desktop is unclear. Test it.
- **U2. Where Cowork command hooks execute: macOS host or Linux VM?** Not stated for standard Cowork (local or cloud mode). This decides what paths, tools (python3/jq) and filesystem a hook can see. Test empirically: have a hook write `uname -a`, `$CLAUDE_PLUGIN_ROOT` and `command -v python3 jq` to a file.
- **U3. Personal-upload file format and validation.** The docs say only "select the plugin package". No doc says whether a personal upload must be `.zip` (vs `.plugin` or a folder), what its size limit is (200 MB uncompressed per [CW-PL], vs 50 MB .zip for org upload per [SUP-ORG]), whether it rejects `bin/`, dotfiles or scripts (as GOV does: "There is no way to ship a script ... through the card"), or whether it applies the six-key skill-frontmatter rule (which would reject `disable-model-invocation` and `hooks`).
- **U4. Executable bit survival.** No doc says whether Cowork's upload or sync keeps Unix `+x` permissions from the zip. Mitigation: use exec form or `bash script.sh` rather than relying on +x.
- **U5. Available tools in the hook runtime.** python3, jq and node are not documented as guaranteed anywhere.
- **U6. `${CLAUDE_PLUGIN_DATA}` in Cowork.** It is documented as `~/.claude/plugins/data/{id}/`. Where that lives in a Cowork session (host, VM, or ephemeral cloud sandbox), and whether it persists between Cowork sessions, is not documented.
- **U7. Updating a personally uploaded plugin.** The re-upload-same-name overwrite rule is documented only for org admin upload and for GOV.
- **U8. Skill-frontmatter `hooks` in Cowork.** Documented for Claude Code. Not confirmed separately for Cowork.
- **U9. Cloud vs local Cowork default.** [SUP-ARCH] says cloud is now the default. Whether this Desktop install runs local or cloud sessions affects U2 and U6. The Team/Enterprise note says those plans "keep chat and Claude Cowork as they are today".
