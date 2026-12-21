# Branches, PRs, and issues

This policy is shared with `codingnanyong/repo-template` and is CI-enforced by `.github/workflows/pr-policy.yml` and `pr-metadata.yml`.

## Branch flow

- `feat/<slug>` → `develop` → `main`. `main` accepts PRs only from `develop`. Never push directly to `develop` or `main` (enforced by a hook).
- Work that belongs to the week in progress goes on `feat/cod-<n>-<slug>`, so `Prepare feature PR` reuses that week's Linear issue. Only work independent of the week uses a bare `feat/<slug>`.
- For weekly posts, `<n>` must be the issue number of the existing automatically recurring weekly parent, whose placeholder title and description are updated in place (see `shared-tracking.md`). Resolve that parent before creating the branch; never use a bare `feat/<slug>` to provision a replacement weekly issue.
- Publishing to Velog/Medium is the release and stays manual.

- The `shared-protected-branches` GitHub ruleset protects `main` and `develop` with
  PR-only changes, deletion/non-fast-forward restrictions, resolved review threads and
  up-to-date `validate`, `validate-flow`, and `apply-metadata` checks from GitHub Actions.
  It has no bypass actors. Required approval count is zero for this solo repository;
  this does not authorize an agent to merge. Reviewable settings are recorded in
  `.github/shared-branch-rules.json`; editing the file does not update GitHub settings.

## Issue pair (automated)

1. Pushing `feat/*` runs `.github/workflows/prepare-feature-pr.yml`. It finds or creates a Linear issue in team `COD`, project "블로그 자동발행", assigned to the active cycle.
2. The workflow finds or creates the mirrored GitHub issue, then opens a Draft PR into `develop`.
3. PR title starts with `COD-<n>`; body contains `Closes COD-<n>` and `Closes #<github-issue>`.
4. On merge into `develop`, CI closes the mirrored GitHub issue and Linear moves the issue to Done.

- Provisioning is keyed by `repository:branch`, so a push or rerun reuses records after a partial failure. If automation fails, rerun `Prepare feature PR` with the existing branch. Never create a second issue pair for the same branch.
- A follow-up to a week whose PR already merged or published (replacement images, the publish status flip) pushes a `feat/cod-<n>-<slug>` branch for the same week; reusing the original branch name is simplest. The automation reuses the pair: it moves a Done Linear parent back to In Progress, reopens a closed mirror GitHub issue, and adds the branch's key to it. Only open PRs count as existing, so the push opens a new Draft PR. Merging the PR closes both again. A canceled Linear issue is still refused.
- If it fails at "Ensure Linear issue" with `USAGE_LIMIT_EXCEEDED`, the Linear free plan's 250 active-issue cap was hit. Archive finished issues, then rerun.
- If `Prepare feature PR` returns authentication HTTP 401, record the failing step and stop repeated retries with that credential. Under existing user approval for the PR, connected GitHub tools may resume the first mirror/PR creation only after checking that neither was created. Reuse the existing weekly Linear parent and exact automation key; preserve the required close references and inspect actual current-head checks before merging. Credential renewal stays separate from this recovery.
- Authentication: prefer repository variable `AUTOMATION_APP_CLIENT_ID` plus secret `AUTOMATION_APP_PRIVATE_KEY`; request a repository-scoped token with Contents read and Issues/Pull requests write. With both App settings absent, `GH_PAT` remains compatible. Partial/broken App configuration must fail without PAT fallback. `LINEAR_API_KEY` is required only when preparing a new issue/PR or explicitly validating credentials.
- Look up and reuse open PRs with the read-only built-in token before requiring creation credentials. Before mutations, verify GitHub reads and Linear viewer; do not claim those reads prove every PAT write permission. `validate_only=true` must not mutate issues/PRs. Retry transient reads only; never blindly repeat a possibly successful mutation. Report preparation errors separately from content CI/review and keep merge/publication under explicit user control.

## PR metadata (automated)

`.github/workflows/pr-metadata.yml` applies these on every PR and fails the check when it cannot:

- **Type label** from the title prefix after `COD-<n>`: `content:` → `type: content`, `docs:` → `type: docs`, `feat:` → `type: feature`, `fix:` → `type: fix`, `ci:` → `type: ci`, `chore:` → `type: chore`, `test:` → `type: test`. Sync PR titles follow the same rule (e.g. `content: sync week 5 published status to main`).
- **Flow label**: `flow: feature` into `develop`, `flow: sync` into `main`.
- **Milestone**: one per technical topic/chapter, named `코딩 도감 #NN <chapter>` (Git, Linux, HTML/CSS, JavaScript, …). Due = that chapter's last publish Monday. Never create one per weekly article or select by the nearest deadline. Create the next topic milestone when its roadmap is set.
- `.github/shared-chapters.json` records confirmed chapter topics, specimen ranges and recurring weekly parent IDs. Register a new weekly parent when it is identified; never invent an issue to fill this map. The workflow matches changed post paths and the weekly branch's parent to the exact topic milestone, including a closed milestone for historical corrections. Contradictory or missing evidence fails before metadata writes.
- Infrastructure-only PRs may explicitly declare `Chapter: #NN` in the body. Unscoped infrastructure and cross-chapter main syncs have no single chapter milestone; the workflow clears an arbitrary inherited milestone. A marker cannot override conflicting content or weekly-parent evidence.
- **Assignee**: `codingnanyong`.
- The mirrored GitHub issue gets the same type label, milestone, and assignee. In Linear, assign the existing weekly parent to the corresponding topic milestone; track the six execution stages within that weekly parent rather than creating stage milestones.
- A merged `feat/*` branch is deleted by the workflow. Repository-wide auto-delete stays off, because it would delete `develop` when a sync PR merges.

## Chapter release

Weekly PRs have no release. When every week of a chapter is on `main`, tag `codigdex-<NN>-<slug>` on that `main` merge commit and publish a GitHub Release. Then close the chapter milestone. The `shared-chapter-release` skill has the procedure.

## Commits and PR text

- End commit messages and PR descriptions with the attribution lines the harness provides.

## Automated review and audit

- Follow `shared-pr-review.md`. Claude handles ready content PRs with same-commit review
  reuse; the configured Codex GitHub integration handles code review with `AGENTS.md` guidance.
- `PR policy` also validates the weekly branch issue number against the title/body and
  GitHub mirror. It does not provision replacement issues when references are wrong.
- `PR automation audit` aggregates current-head review/CI evidence in Actions Summary.
  It is an informational snapshot, not an approval, required-check configuration or auto-merge.
