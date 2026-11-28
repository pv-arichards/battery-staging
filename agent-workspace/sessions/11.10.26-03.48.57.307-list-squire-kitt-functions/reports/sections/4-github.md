# 4. GitHub, 2026-10-11 to 2026-11-10

Method: `gh pr list` / `gh search` / `gh api` GET only, run 2026-11-10. Logins matched to names only where the GitHub profile name shows it: dmartin-planview = Darren Martin, pv-rbaumgardner = Ryan Baumgardner, pv-rniemeyer = Ryan Niemeyer, pv-jbush = Josh Bush, etotte1 = Eric Totte, pv-emanor and elijahmanor = Elijah Manor (profile names, api.github.com/users/<login>). pv-slacroix has no profile name, so it is shown as the login (guess from the login pattern only, not confirmed).

## ps-p0/Planview.Capabilities

Team activity: 2 PRs created in the window.

- #64 "Initial factstore and early policy work" - pv-slacroix - created 2026-11-05 - MERGED 2026-11-06 - https://github.com/ps-p0/Planview.Capabilities/pull/64 - (summary) first work on the fact store and policy; the PR says it is far from complete (no tests, primary keys not correct, hardcoded policy). Approved by dmartin-planview, pv-rniemeyer, vrimkus.
- #67 "Fix review findings on the fact store and policy engine (#64)" - dmartin-planview - created 2026-11-06 - CLOSED, not merged (closed 2026-11-06) - https://github.com/ps-p0/Planview.Capabilities/pull/67 - (summary) fixes four Copilot review comments on #64, targeting the #64 branch, not main.

Commits on the default branch in the window: 43 in total; 1 by pv-slacroix, 0 by other named team logins (author counts from `commits?since=..&until=..`).

## ps-p0/Planview.Framework

Team activity: 1 PR created in the window.

- #104 "Add the storage engine for the fact store" - pv-slacroix - created 2026-11-04 - MERGED 2026-11-06 - https://github.com/ps-p0/Planview.Framework/pull/104 - (summary) the storage engine behind the fact store: the write path (change sets, history, outbox), the reader's server side, per-tenant id blocks, and the metadata store on DynamoDB. Approved by stp-pv, pv-rniemeyer, dmartin-planview.

Commits in the window: 83 in total; 1 by pv-slacroix, 0 by other named team logins.

## pv-platforma/dovetail (only projects/PI)

PRs created in the window that change a file under projects/PI/ (checked per PR with the pulls files API; 7 of the 166 PRs created in the window). Two are by named team members; the rest are other authors and are marked.

- #10444 "feat(PI): initial policy api and ui scaffolding with policy grid" - pv-rbaumgardner (Ryan Baumgardner) - created 2026-10-27 - MERGED 2026-11-09 - https://github.com/pv-platforma/dovetail/pull/10444 - (summary) first data model for policies, a local-only call to get all policies, and the first screen with the policy grid. Commented on by pv-rniemeyer; approved by dcneiner.
- #10531 "feat(PI): adds initial policy toolbar and filter" - pv-rbaumgardner (Ryan Baumgardner) - created 2026-11-09 - OPEN - https://github.com/pv-platforma/dovetail/pull/10531 - (summary) adds the first toolbar and a working filter for policies.
- Not named team members (shown for context): #10443 "PI: add Outcome Tracking toolbar" (dawik, merged 2026-11-03); #10499 "PI: add Outcome Tracking create modal" (PushkarChandPlanView, merged 2026-11-04); #10513 "PI: persist outcomes locally, list them and validate the create modal" (dawik, merged 2026-11-09); #10533 "PI: drop OutcomesProvider and use React Query hooks directly" (pv-viktor, open); #10535 "PI: show outcomes in a Grid with owner avatars" (pv-viktor, open). Links: https://github.com/pv-platforma/dovetail/pull/<number>.

Commits touching projects/PI in the window: 4 (2 dawik, 1 pv-rbaumgardner, 1 PushkarChandPlanView).

## Gaps

- No PRs found in any of the three repos where etotte1 (Eric Totte), pv-jbush (Josh Bush), pv-emanor or elijahmanor (Elijah Manor) is author, reviewer or involved (`involves:` search, created in window). Their activity may be under a different login or outside these repos.
- pv-slacroix: no profile name, so the match to Shawn Lacroix is by login only.
- PRs created before 2026-10-11 but updated inside the window: the search `involves:<team login> updated:>=2026-10-11 created:<2026-10-11` returned nothing for any named team login in the three repos. Dovetail PRs touching projects/PI by any author were only checked for PRs created in the window.
- First run of the `involves`/`reviewed-by` searches hit the GitHub search rate limit (HTTP 403 "API rate limit exceeded"); it was re-run after the limit reset and the numbers above come from the re-run.
- Other-author PRs in Capabilities and Framework (for example danrubAtPlanview, stp-pv, vrimkus) were not listed because they are not named team members; the team may include logins not mapped here.
