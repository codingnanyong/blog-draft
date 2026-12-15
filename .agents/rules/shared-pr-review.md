# Automated PR review and audit

## Default workflow

The user prefers automation and connected tools for repeatable checks. During PR work,
proactively inspect the available status, branch, issue and review evidence using read-only
tools. Reuse existing workflows and issue pairs. Do not ask the user to repeat checks that
can be performed safely with the available tools.

Authorization for pushes, PR creation, merges, external messages and publication remains
governed by `shared-authority.md`. Preparing automation files locally does not activate
them on GitHub. Report deployment and live execution separately from local tests.

## Roles

- Deterministic CI checks file integrity, known secret patterns, required metadata and
  branch/issue references. Keep mechanical checks in CI instead of spending AI reviews on them.
- Claude reviews posts, templates, reference assets and human-facing documentation for
  clarity, KO/EN consistency, supported claims and series conventions. It runs only for
  ready PRs with content changes, and reuses a successful review of the same PR/head SHA.
- Codex's existing GitHub integration supplies code review. Root `AGENTS.md` defines its
  review focus. Do not add an additional workflow that posts `@codex review` on the same
  events; it would duplicate the already configured automatic review. Separate paid
  Security Review remains opt-in and must not be reported as having run without evidence.
- GitKraken/GitLens supplies Git operations, change/history inspection and, when its hooks
  are trusted and working, agent activity display. That activity is not review approval.

## Content review checklist

- Read `shared-authority.md`, `shared-series-voice.md`, `shared-post-files.md`, and `templates/shared-post-template.ko.md` / `.en.md` before judging a post's structure. The series uses specimen info, first impression, observations, summary, and a closing Codigdex note with the registration image last. Follow the templates and nearby posts; do not impose a generic Introduction / Body / Closing / References skeleton or a fixed number of observations. Sources may be linked inline.
- Check required frontmatter and consequential KO/EN meaning differences, code, corresponding headings, and image sequence. Apply the Medium table restriction from `shared-series-voice.md`: Korean tables become equivalent English lists. That intentional format difference is not a localization mismatch.
- Resolve actual post image references and preserve approved assets. Template placeholder paths and numbers are instructions for a future draft, not missing final image files. Use `shared-images.md` for visual roles and `shared-post-files.md` for the applicable reading-order or historical numbering rule.
- Respect confirmed publication evidence and report unsupported publication claims or unrelated frontmatter/heading changes. Review prose for consequential factual errors, typos and confusing wording; separate optional suggestions from blocking findings. Use `.agents/agents/claude-post-checker.md` for the mechanical draft checklist and let deterministic CI handle formatting and integrity checks.

## Read-only automation audit

`PR automation audit` refreshes an Actions Summary on PR changes, review activity, trusted
review-bot summary changes and completion of the existing CI workflows. The workflow
never posts comments, creates/replaces issues, changes review state, enables auto-merge
or publishes anything.

- Resolve open same-repository PRs before starting the audit job. Workflow-completion
  events must match the current head SHA; skip closed PRs and unrelated protected-branch
  push runs. Group audit jobs by resolved PR number across event types. Read the audit
  implementation from the default branch; its new resolver activates on main.

- Match `feat/cod-<n>-*`, the PR's `COD-<n>` title, its Linear close reference, and the
  open GitHub mirror issue. Independent `feat/<slug>` branches still use the existing
  provisioning workflow. `develop` → `main` keeps the existing mirror exemption.
- Check the current head SHA, not merely the latest green review or check on another commit.
- Accept Codex's structured completion record only from its actual GitHub bot identity.
  Missing, stale, malformed or unresolved results are not passes. If its summary schema
  changes, report an unknown result rather than guessing from natural-language comments.
- A successful Claude workflow is evidence only if its actual review job succeeded.
  A skipped job, a draft run or a review on another PR is not a completed content review.
- Require the successful execution-verification step too: the upstream action can return
  green after skipping a workflow that differs from the default branch. During that
  bootstrap, report content review as pending; preserve the provider's authentication
  checks and verify a real review after the reviewed workflow lands on main.
- Paginate file, run, job and comment lists; fail an incomplete changed-file listing.
  If the PR moves during inspection, mark the snapshot superseded.
- Report `draft`, `waiting`, `attention`, `superseded`, or `ready-for-human-review`.
  The audit job succeeding means the report was generated, not that merging was approved.
- The audit reads GitHub issue metadata, not live Linear/Notion state. Continue the normal
  publish-followup reconciliation for those services; merging is not publication.

## Validation and rollout

- Test policy, routing, freshness, deduplication and failure cases offline with
  `node --test tests/shared-test-pr-automation.cjs`, alongside the existing Python checks.
- AI review execution and GitHub event delivery are integration checks, not claims made
  from mocks. After an authorized push, inspect the actual PR's Actions and bot results.
- When the Claude workflow itself changes, preserve the default-branch identity check and report content review as pending during bootstrap. After the authorized main sync, rerun the original run's classification job and its dependent review, then verify the actual review job and execution-verification step for that PR/head. Do not create an extra issue or claim a skipped job completed the rollout.
- `issue_comment`, `workflow_run` and manual-dispatch behavior need the audit workflow
  on the default branch. Follow `feat/*` → `develop` → `main` for full activation.
- The audit Summary is informational. Keep branch policy and deterministic checks as the
  enforceable PR checks. Configure required checks on GitHub separately when authorized.
