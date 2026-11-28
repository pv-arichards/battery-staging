# 4. GitHub gaps closed, 2026-10-11 to 2026-11-10

Method: `gh pr list/view`, `gh search prs`, `gh api` (GET only), run 2026-11-10. Nothing was created, commented, reviewed or edited. Window = 2026-10-11..2026-11-10.

## Added PRs and commits

### projects/PI in pv-platforma/dovetail
- PRs created before 2026-10-11 and updated in the window: `gh pr list -R pv-platforma/dovetail --state all --search "updated:2026-10-11..2026-11-10 created:<2026-10-11"` returned 49 PRs. The files of each (pulls files API, paginated) were checked: 0 touch `projects/PI/`. No added PI PRs. Nothing failed in that check.
- Commits touching `projects/PI` in the window (`gh api repos/pv-platforma/dovetail/commits -f path=projects/PI -f since=2026-10-11T00:00:00Z -f until=2026-11-10T23:59:59Z`, default branch): 4, all already in section 4 (https://github.com/pv-platforma/dovetail/commit/...): 6ac1af0c dawik 2026-11-09 (#10513); f0e37833 pv-rbaumgardner 2026-11-09 (#10444); 38cb2164 PushkarChandPlanView 2026-11-04 (#10499); c9cd2839 dawik 2026-11-03 (#10443). No new commits.

### PRs created before the window, updated or merged inside it
- Planview.Capabilities (3 found, none by a named team login):
  - #10 "Build and publish the capability-bundle image" - stp-pv - created 2026-10-08 - MERGED 2026-10-14 - https://github.com/ps-p0/Planview.Capabilities/pull/10
  - #5 "Port Graphmetadata, Calendar and ResourceManagement into graph, scheduling, capacity, resources and shared, with PostgreSQL support" - danrubAtPlanview - created 2026-10-04 - MERGED 2026-10-12 - https://github.com/ps-p0/Planview.Capabilities/pull/5
  - #3 "Rebase example/graph onto main, exclude Oracle tests from CI" - tomek-pv - created 2026-10-01 - CLOSED 2026-10-12 - https://github.com/ps-p0/Planview.Capabilities/pull/3
- Planview.Framework (1 found, not a named team login):
  - #11 "Port Planview.Runtime 0.0.57: Versioning + Onboarding domains..." - danrubAtPlanview - created 2026-09-22 - merged 2026-09-23, last updated 2026-10-23 - https://github.com/ps-p0/Planview.Framework/pull/11

### Window-created PRs (full list, for the record)
- Capabilities: 60 PRs (numbers 12 to 77) were created in the window, not 2 as section 4 said. Section 4 counted only team-member PRs. Full list by `gh pr list -R ps-p0/Planview.Capabilities --state all --search "created:2026-10-11..2026-11-10"`. Many authors: danrubAtPlanview, stp-pv, vrimkus, omohylin-planview, dawik, tomek-pv, and others.
- Framework: 65 PRs (numbers 20 to 115) were created in the window, not 1. Mostly danrubAtPlanview ("Nima" work). Full list by the same command on ps-p0/Planview.Framework.
- Both commands used `--limit 100`; counts are below 100, so nothing was cut off.

## People and logins

Matching method: `gh api search/users?q="<name> in:name"` for candidates, then `gh api users/<login>` (profile name, company), then `gh api orgs/<org>/members` (ps-p0 and pv-platforma) to see which are members.

- Eric Totte: `etotte1`. Profile name "Eric Totte", company "Planview Enterprise". Member of ps-p0 and pv-platforma.
- Josh Bush: `pv-jbush`. Profile name "Josh Bush", no company, account created 2026-08-04. Member of both orgs. The search also returned `digitalBush` and `upandrun`; neither is an org member, so they were not used.
- Elijah Manor: `pv-emanor` (profile name "Elijah Manor", company "Planview", created 2026-08-04, member of both orgs) and `elijahmanor` (profile name "Elijah Manor", company "Planview", created 2009-05-19, not found in the org member list grep).
- Activity in the window, three repos (searches `author:`, `reviewed-by:`, `commenter:`, `involves:` each with `updated:2026-10-11..2026-11-10`, per login per repo): 0 PRs for etotte1, pv-jbush, pv-emanor, elijahmanor in all three repos. Their work is not in these repos in the window.
- pv-slacroix: see next lines.

### Is pv-slacroix Shawn Lacroix?
- `gh api users/pv-slacroix`: name empty, company empty, created 2026-08-04. It is a member of both ps-p0 and pv-platforma (HTTP 204 on `orgs/<org>/members/pv-slacroix`).
- Commit author name on its commits (#64 merge commit 4e3a6db4 in Capabilities, #104 commit a5c87091 in Framework): "pv-slacroix". No real name shown.
- A different account, `slacroix`, has profile name "Shawn Lacroix" (created 2012-06-02, no company). It is NOT an org member of ps-p0 or pv-platforma in the grep above.
- Result: NOT CONFIRMED. Nothing on GitHub links `pv-slacroix` to the name Shawn Lacroix. The login pattern is similar and `slacroix` is a real "Shawn Lacroix" account, but that is a match of spelling only. Needed to confirm: an org directory entry, a Slack/Glean profile, or Shawn himself.
- Activity: 1 PR authored each in Capabilities (#64) and Framework (#104); no PRs in dovetail.

## What the PRs say they do

All text below is the PR body as read with `gh pr view <n> --json body`.

- Capabilities #64 (pv-slacroix, https://github.com/ps-p0/Planview.Capabilities/pull/64): "This includes the initial work at the factstore." Then: "Note that this is far from complete:" with the list "no tests, structure may be wrong, etc", "primary keys are not correct for facts", "the events published are raw changesets", "relationships between facts are basic", "unit of work is just a stub". And: "The policy work is also very far from complete. Hardcoded policy, tables are not close to final." A bot comment on the PR records the release as `capability-bundle/v0.15.0` and lists Copilot review findings (Kafka partitions blocked, schedule sync, duplicate seed policies, polling timeout).
- Framework #104 (pv-slacroix, https://github.com/ps-p0/Planview.Framework/pull/104): "This pull request introduces the storage engine behind the fact store: the transactional write path (change sets, history and the outbox), the server side of the fact reader's IQueryable, per-tenant id block reservation, and the metadata store on DynamoDB." Bot comment: released as `v0.14.2`.
- Capabilities #67 (dmartin-planview, https://github.com/ps-p0/Planview.Capabilities/pull/67, closed not merged): "Fixes the four Copilot review comments on #64. Targets `feat/factstore_domain`, so it merges into #64 and not into `main`."
- dovetail #10444 (pv-rbaumgardner, https://github.com/pv-platforma/dovetail/pull/10444): "This PR adds the initial data modeling for policies and api call (local only) to get all policies. We are also adding the initial UI scaffolding with the policy grid." Card link: https://planview.leankit.com/card/2537317355.
- dovetail #10531 (pv-rbaumgardner, https://github.com/pv-platforma/dovetail/pull/10531, open): "Adds the initial toolbar and filter (with functionality) for policies". Card link: https://planview.leankit.com/card/2537628105.

### How the parts connect
- Stated in the bodies: #64 (fact store and policy in Capabilities) uses the word "factstore"; #104 (Framework) builds "the storage engine behind the fact store". #67 states it fixes #64. Neither #64 nor #104 names the other PR in its body.
- Stated: #10444 and #10531 are the policy screens (grid, then toolbar and filter), with a "local only" call for policies in #10444.
- Not stated in any body: that the dovetail PI screens call the Capabilities policy code, or that #64 consumes the Framework release from #104. The link between them is inferred from the shared words "fact store" and "policy" only (ⁱⁿᶠ; reason: the PR bodies do not say it and the code was not read. Fix: read the Capabilities #64 file list for a Planview.Framework package version and the dovetail #10444 files for the policy API URL).

## Still not reachable

- Nothing returned a permission error or rate-limit error in this run (the slow multi-search loop took longer than 120 seconds and ran in the background; all queries finished).
- Not reachable by GitHub alone: the link of `pv-slacroix` to the real person Shawn Lacroix (needs a non-GitHub source).
- Not checked: PI-related PRs in other dovetail paths; dovetail branch commits other than the default branch; PRs in other repos. Out of scope for this task.
- `elijahmanor` was not found in the grep of the org member lists. Listing members shows only public/visible members to this token; it may still be a member. Fix: ask the org owner.

## Second pass

Method: `gh api --paginate repos/<repo>/pulls/<n>/files` (all pages; #64 has 191 files, #104 has more than 80, all read via filename filters) and `gh api orgs/<org>/members/<login> -i`. Quotes are from the file patches.

### Does Capabilities #64 depend on the Framework storage engine from #104? YES, stated in the file itself
- `Directory.Packages.props` in #64 (https://github.com/ps-p0/Planview.Capabilities/pull/64/files): `-    <PlanviewFrameworkVersion>0.13.0</PlanviewFrameworkVersion>` changed to `+    <PlanviewFrameworkVersion>0.14.2</PlanviewFrameworkVersion>`, with the added comment: "0.14.2 (released 2026-11-06) is the first release with the storage engine (Planview.Framework.Storage.*, Framework #104) that the factstore domain builds on."
- Same file adds: `<PackageVersion Include="Planview.Framework.Storage" Version="$(PlanviewFrameworkVersion)" />`, `...Storage.Core`, `...Storage.DynamoDb`, `...Storage.Postgresql`.
- `domains/factstore/src/Planview.Capabilities.FactStore.Builder/Planview.Capabilities.FactStore.Builder.csproj`: `<PackageReference Include="Planview.Framework.Storage" />` and `<PackageReference Include="Planview.Framework.Storage.Core" />`. Its header comment: "the writer that turns a write into one storage-engine change set".
- `...FactStore.Sdk.csproj`: `<PackageReference Include="Planview.Framework.Storage" />`, `<PackageReference Include="Planview.Framework.Storage.Core" />`; comment: "IFactReader straight from the storage engine's replica".
- Policy hosts `Policy.Builder.Mvc.csproj` and `Policy.Retriever.Mvc.csproj`: `<PackageReference Include="Planview.Framework.Storage.DynamoDb" />` and `<PackageReference Include="Planview.Framework.Storage.Postgresql" />`.
- Framework #104 side: its `Directory.Packages.props` patch adds `AWSSDK.DynamoDBv2` 4.0.14; its release is `v0.14.2` (bot comment on #104), the same number #64 pins.

### Does the policy code depend on the fact store (inside #64)? YES
- `Planview.Capabilities.Policy.Builder.csproj`: `<!-- IFactClient: writes go to the fact store's Write Actor grain, so the process is in the fact store's Orleans cluster. -->` with a ProjectReference to `...FactStore.Sdk.csproj`, and `...FactStore.Sdk.ServiceBus.csproj` ("The committed write events that keep the schedules in step with the policies.").
- `Policy.Models.csproj`: comment "the records here are the fact store's entity definitions (RegisterFact<T>)" with ProjectReferences to FactStore.Shared and FactStore.Sdk.
- #67 (https://github.com/ps-p0/Planview.Capabilities/pull/67) changes files in both `domains/factstore/` and `domains/policy/` (9 files), consistent with the above.

### Do the dovetail PI policy screens call the Capabilities policy code? By route and shape YES, but no stated link; connection not proven by any file
- dovetail #10444 `projects/PI/pages/configuration/policies/api/endpoints.ts`: `const DEFAULT_BASE_ROUTE = 'http://localhost:49423/api/v1';`, `const BASE_ROUTE = process.env.PI_POLICIES_API_BASE_URL || DEFAULT_BASE_ROUTE;`, `export const policiesPath = BASE_ROUTE + '/policies';`. `getPolicies.ts`: `piFetch<Policy[]>(policiesPath, { signal })`. `rspack.core.dev.ts` and `rspack.module.dev.ts` add `'process.env.PI_POLICIES_API_BASE_URL'`.
- Capabilities #64 `domains/policy/src/Planview.Capabilities.Policy.Sdk.Rest/Controllers/PoliciesController.cs`: `[Route("api/v1/policies")]` with `[HttpGet]` as the first action; `domains/policy/GUIDE.md` line 13: "Public REST API (`api/v1/policies`)".
- So the dovetail path `/api/v1/policies` matches the Capabilities route `api/v1/policies`. That is a path match; no file names the Capabilities repo, and the port 49423 was not found in the #64 files I opened (GUIDE.md, Sdk.Rest controllers, .cyaml configs). Neither PR names the other. Verdict: the dovetail screen is written against a local server whose route matches the Policy REST API in #64, but this is a path match, not a quoted reference. Still ⁱⁿᶠ for "same server"; reason: no file ties the port or repo. Fix: ask Ryan Baumgardner or check the dovetail PI README or Capabilities port registry (#73).
- Dovetail #10444's `types.ts` has `status: 'Active'` and `ruleType: 'InitiativeLinkedToOutcome'`, a narrower shape than the Capabilities policy record (not compared field by field).
- #10531 (toolbar and filter) changes only `projects/PI/.../policies/` UI and translation files; no API or Capabilities reference.

### elijahmanor membership
- `gh api -i orgs/ps-p0/members/elijahmanor`: HTTP 404 Not Found. `gh api -i orgs/pv-platforma/members/elijahmanor`: HTTP 404 Not Found.
- `pv-emanor` in both orgs: HTTP 204 No Content (member).
- 404 means not a member as seen by this token (it also covers "not visible to the token"). Treat elijahmanor as not a member; pv-emanor is the org login for Elijah Manor.

## Third pass

Method: `gh api --paginate repos/ps-p0/Planview.Capabilities/pulls/73/files` (35 files), `gh api repos/ps-p0/Planview.Capabilities/contents/<path>` on the default branch `main`, the `git/trees/main?recursive=1` file list, and `gh api search/code?q=49423+repo:ps-p0/Planview.Capabilities` (total_count 0).

Result: port 49423 is NOT the policy API's port in Capabilities. Port 49423 appears nowhere I read: not in PR #73's added `eng/aspire/ports.json`, not in `eng/aspire/apphosts/Policy.AppHost/Properties/launchSettings.json`, not in any json/yml/yaml/cs/md/cyaml/props file on `main` whose path contains polic, aspire, compose, docker or launch, and the code search for 49423 in the repo returned 0.

Ports that the files do give (`eng/aspire/ports.json` on main, quoted):
- `"policy-retriever": { "http": 16114, "grpc": 16118 },`
- `"policy-builder":   { "http": 16115, "grpc": 16119, "silo": 11115, "proxy": 30105 },`
- `"gateway":          { "http": 16116 },`
- `"policy":       { "dashboard": 15171, "otlp": 19171, "resourceService": 20171 },` (the Aspire dashboard, not the API)
- `Policy.AppHost/Properties/launchSettings.json`: `"applicationUrl": "http://localhost:15171",`

Where the public `api/v1/policies` REST route runs: `domains/policy/GUIDE.md` on main: `| Gateway | `policy sdk api rest factstore metadata storage postgresql Metaverse.Client` | Public REST API (`api/v1/policies`) |`. The ports file gives the gateway `http: 16116`. So by Capabilities' own files the policies REST API is on the gateway (16116) in the Aspire setup; dovetail #10444's default `http://localhost:49423/api/v1` does not match any port listed. 49423 may be a port from another local setup (for example the Planview.Launcher, not read here) or a placeholder. ⁱⁿᶠ; reason: no file in the three repos states what serves 49423. Fix: ask Ryan Baumgardner (pv-rbaumgardner), or read the dovetail PI README and the Planview.Launcher config.

## Fourth pass

Method: `gh api repos/pv-platforma/dovetail` (default branch is `master`), the `git/trees/master?recursive=1` list (7,224 files), then `gh api repos/pv-platforma/dovetail/contents/<path>` for: `projects/PI/README.md`, `ARCHITECTURE.md`, `CONVENTIONS.md`, `shared/api/README.md`, `projects/PI/package.json`, every file under `projects/PI/` ending .md/.json/.ts/.tsx/.js/.yml/.yaml/.env*, and root `README.md`, `AGENTS.md`, `CLAUDE.md`, `rspack.core.dev.ts`, `rspack.module.dev.ts`, `rspack.common.ts`. The tree has no `.env` files (committed). No vite or webpack config exists (the build is rspack). No proxy setting was found in the rspack files read (grep for "proxy" matched nothing in them).

What they state about the policy API:
- The only mention of port 49423 in the whole of `projects/PI/` and the root docs is `projects/PI/pages/configuration/policies/api/endpoints.ts` line 1: `const DEFAULT_BASE_ROUTE = 'http://localhost:49423/api/v1';` and line 3: `const BASE_ROUTE = process.env.PI_POLICIES_API_BASE_URL || DEFAULT_BASE_ROUTE;`.
- `rspack.core.dev.ts` (line 224-225) and `rspack.module.dev.ts` (lines 53-54) only pass the variable through: `'process.env.PI_POLICIES_API_BASE_URL': JSON.stringify(process.env.PI_POLICIES_API_BASE_URL)`. Nothing sets its value.
- `projects/PI/README.md`, `ARCHITECTURE.md`, `CONVENTIONS.md`, `shared/api/README.md`, root `README.md`, `AGENTS.md`, `CLAUDE.md`: no mention of the policy API, 49423, or `PI_POLICIES_API_BASE_URL` (grep for "49423|PI_POLICIES|polic" returned nothing in the root files; the PI doc greps showed no matching policy or backend line).
- Other ports in the files are unrelated: `projects/PI/package.json` `"port": 3014` under `"moduleFederation"` is the dev port of the PI front-end module itself. `README.md` says to run PI via `pnpm run dev:core:fed` and "there is no way to run PI by itself. You must run it embedded in Ensemble."
- Result: dovetail does not say what serves port 49423. Its docs only show that the screen calls `http://localhost:49423/api/v1/policies` unless `PI_POLICIES_API_BASE_URL` is set. Combined with the third pass (49423 not in Capabilities' port file), the server behind 49423 is still unknown from the named repositories. ⁱⁿᶠ; reason: no file states it.

Outside the named repositories (not read, per instruction): Planview.Launcher, and anything it configures.
