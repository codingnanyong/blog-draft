# Repository Structure & Writing Guide

## Folder layout

```
posts/
  YYYY/
    MM/
      #NNN_post-slug/
        index.ko.md
        index.en.md
        images/
          thumbnail.png
          thumbnail.en.png
          01-body-image.png
          01-body-image.en.png
templates/
  shared-post-template.ko.md
  shared-post-template.en.md
```

Each post keeps its per-language Markdown files (`index.ko.md` for Velog, `index.en.md` for Medium) and localized images together in one folder. Folder names use the `#NNN_post-slug` format, where `NNN` is the three-digit Codigdex dex number of that week's specimen (the same `dexNumber` as the codigdex game), e.g. `#001_git`. Quote these paths in a shell, since `#` otherwise starts a comment. Markdown references images with a relative path in the form `./images/filename`.

## Agent configuration (`.agents/`)

The rules shared by Claude and Codex are split by role under `.agents/`. Codex reads `AGENTS.md`, while Claude Code reads `CLAUDE.md`; both point to the same shared assets.

| Folder | Role | Examples |
| --- | --- | --- |
| `.agents/rules/` | Shared rules, one topic per file | `shared-series-voice.md`, `shared-images.md`, `shared-git-pr-policy.md`, `shared-tracking.md` |
| `.agents/skills/` | Shared step-by-step procedures | `shared-weekly-post`, `shared-weekly-images`, `shared-publish-followup`, `shared-chapter-release` |
| `.agents/hooks/` | Shared checks and Git/agent adapters | `shared-guards.py`, `shared-secrets.py`, `shared-git-hook.py`, `claude-guard.py`, `codex-guard.py` |
| `.agents/agents/` | Claude-only subagents for long-output work | `claude-post-checker.md`, `claude-tracker-auditor.md` |

Shared support assets use `shared-<name>` by default; agent-specific assets use `claude-<name>` or `codex-<name>`. Skill and plugin prefixes belong on their subfolder names. Required entrypoint and manifest names such as `README.md` and `SKILL.md` stay unchanged.

## Boundaries for executable code and validation

| Location | Responsibility | Credentials |
| --- | --- | --- |
| `posts/`, `references/`, `templates/` | Posts, images, and writing material | Never stored here |
| `docs/kor/`, `docs/eng/` | Human-facing structure and operating guidance | Never stored here |
| `.agents/rules/`, `.agents/skills/` | Shared policies and procedures | Refer to environment variable names only |
| `.agents/hooks/` | Offline policy checks | None required |
| `.claude/`, `.codex/` | Host-specific hook wiring | Do not commit personal tokens or hook trust state |
| `.github/scripts/`, `.github/workflows/` | GitHub automation and validation entry points | Actions secrets only for external integration steps |
| `tests/shared-test-repository.py` | Regression tests in temporary repositories | Synthetic values; no external API calls |

Record policy in [.agents/rules/shared-security.md](../../.agents/rules/shared-security.md); host adapters translate inputs and outputs. Keep existing skill-specific scripts next to the owning skill. Check callers and ownership before moving a file.

### Local validation

Install Git, a POSIX shell (Git Bash on Windows), Python 3.11+, and Node.js 22+. A Windows Microsoft Store execution alias alone is not a Python installation.

```bash
python --version
git config --local core.hooksPath .agents/hooks/git
python -B tests/shared-test-repository.py
node --test tests/shared-test-pr-automation.cjs
python -B .github/scripts/shared-check-repository.py
```

Git hooks inspect staged files and block if Python, an adapter, or Git inspection is unavailable. The credential-free `Repository checks` workflow validates known secret patterns, required post metadata, language pairs and matching dates/statuses, image paths, and PNG signatures. A signature check does not replace full image decoding. Secret-pattern checks do not constitute a scan of all historical commits or arbitrary passwords.

Codex uses its own adapter for Bash and `apply_patch`. Review and trust new project hooks before expecting automatic execution. In VS Code, open Codex Settings and select **Hooks** in its left navigation, below `MCP servers`. Enter `/hooks` **inside Codex CLI**; it is not a regular shell command or a VS Code Command Palette command. Approval reminders in Codex are advisory context, not automatic authorization or a complete blocking boundary. Preserve user-wide GitKraken hooks/MCP and enterprise security wrappers separately from project configuration.

### Using GitLens and GitKraken

On macOS, use **GitKraken Desktop → Open repository** to open the local checkout. Confirm the repository and current branch at the top, then select a commit in the central graph to inspect changed files and merge history. Local history is available without a GitHub connection. Check actual PR results on GitHub under **Checks**, and workflow executions under **Actions**. Installing Desktop does not verify agent activity hooks or MCP connectivity.

The table below describes the **GitLens** editor extension. `gk.exe` is a Windows example and should not be copied as a macOS command.

| Goal | Where to look | Usage |
| --- | --- | --- |
| Inspect current edits | Top `WIP` row in GitLens Commit Graph → file list in `Working Changes` | Select a file to compare changes. Checkboxes stage files; opening a diff is separate |
| Trace commits and branches | `Ctrl+Shift+P` → `GitLens: Show Commit Graph View` | Select a commit to inspect its files and merge history |
| Monitor Codex activity | GitLens `Working Changes` → `AGENTS` | Inspect active and past sessions. `past` means ended; it does not verify live tracking |
| Review hooks | Codex Settings → `Hooks`, or `/hooks` inside the CLI | Review GitKraken's `gk.exe ... ai hook run --host codex` separately from project policy hooks |
| View PRs | Check GitHub in `GitLens: Open Integrations Settings`, then `GitLens: Open Launchpad` | GitKraken account sign-in and provider connection are separate. Check Launchpad's Pro requirements too |

MCP lets the agent call Git tools; hooks send activity events to GitLens. Successful MCP reads do not verify live session display. In this chat, ask for a GitKraken change summary, comparison against `develop`, or a proposed commit grouping without applying it. Existing authorization rules govern commits, pushes, PR creation, and merges. GitLens reads the same local repository and reflects file edits in its change list.

References: [Codex hooks](https://learn.chatgpt.com/docs/hooks), [GitLens getting started](https://help.gitkraken.com/gitlens/gitlens-start-here/).

### Automated PR review

The audit first resolves open same-repository PRs and checks that workflow-completion events match the current PR commit. Without a target, it skips the audit job; otherwise, it groups runs by PR number across event types. Closed PRs and plain push completions on `main` or `develop` do not trigger a full audit. The implementation is read from the default branch, so verify complete new filtering behavior after merging it into `main`.

Use connected tools and existing automation for repeatable checks first. Claude handles content; Codex focuses on consequential errors, policy and automation risks; CI handles deterministic conditions. See the [shared PR review policy](../../.agents/rules/shared-pr-review.md).

1. An authorized `feat/*` push lets the existing `Prepare feature PR` workflow prepare the issue pair and Draft PR. Its generated body includes the automation guide.
2. Normal CI runs on drafts. When a PR with content changes becomes ready, Claude reviews its content. A successful actual review job on the same PR/head SHA is reused. New commits receive a new review and superseded in-progress reviews are canceled.
3. Codex uses the existing GitHub automatic review configuration and `AGENTS.md` Code Review Rules. No additional bot-mention workflow duplicates those requests. Separate Security Review is not enabled automatically.
4. `PR automation audit` reads PR/review activity and completion of existing CI workflows. Open **Actions → PR automation audit → latest run for the PR → Summary**. It checks the title/body/weekly-branch IDs against the open GitHub mirror and aggregates review/check evidence for the current commit.

| Report state | Meaning |
| --- | --- |
| `draft` | Draft stage; completed AI reviews are not expected yet |
| `waiting` | Current-commit evidence is pending, missing or stale |
| `attention` | Issue-link errors, failed checks or unresolved findings need attention |
| `superseded` | The PR changed during inspection; a new snapshot is needed |
| `ready-for-human-review` | Configured current-commit evidence is present; human review follows |

The audit is read-only: it does not change comments, issues, branches, reviews or merge state. A green audit workflow means the report was generated. Missing/stale reviews and unfamiliar result formats are not treated as passes. The report checks GitHub mirror metadata, not live Linear/Notion status.

Local files are not deployment. Verify live CI after an authorized push and merge; `issue_comment`/`workflow_run` refreshes activate once the workflow reaches the default branch. Preserve `feat/*` → `develop` → `main`. The report does not replace human approval, actual publication or a separate Security Review.

### PR preparation authentication and recovery

`Prepare feature PR` first finds open PRs with the read-only built-in `GITHUB_TOKEN`. An existing PR is reused without requiring PAT, App or Linear credentials. Credentials are selected only when creation is needed.

- Preferred App path: set repository variable `AUTOMATION_APP_CLIENT_ID` and secret `AUTOMATION_APP_PRIVATE_KEY` together. Install the App on this repository with Contents read and Issues/Pull requests write. Each run mints a token scoped to this repository and revokes it at job completion.
- If both App settings are absent, retain the `GH_PAT` compatibility path. The PAT needs the same repository permissions. Partial App configuration and App token/authentication failures do not silently fall back to PAT.
- Before writes, validate GitHub repository/issue/PR reads and the Linear `viewer` through real API requests. Successful reads cannot prove every PAT write permission; check its configured permissions too. Never print credentials or response bodies.
- Do not retry `401`/`403`; identify the credential/access setting to repair. Retry only read-only `429`/`5xx` and network failures, with bounded attempts. Never blindly repeat an ambiguous creation request; rerun the same branch to reconcile existing issues and PRs.
- Manual `validate_only=true` checks credentials without changing issues or PRs. The Summary distinguishes preparation and failed stages from PR content checks/reviews. It does not turn failures into success or approve merge/publication.

Helpers execute from protected `develop`. Bootstrap through existing PR #172, landing helpers and workflow together on develop, then syncing to main. The inline read-only PR lookup can reuse this bootstrap PR before the helpers are available. Token renewal, App installation and secret registration are separate from code deployment; run validation-only mode after the default branch is updated.

### Protections configured separately on GitHub

GitHub secret scanning and push protection were also enabled that day and verified as `enabled` through the API. This does not establish that historical alerts were reviewed. On 2026-12-08, rechecking confirmed that `GH_PAT` was updated after the 401 failure in run #87 and validation run #88 completed reads successfully. Run #92 subsequently failed with HTTP 404 at the preflight URL, rather than an expired credential; PR #176 delivered the URL correction. Unlike run #93, which reused an existing PR, the [improvement branch run](https://github.com/codingnanyong/blog-draft/actions/runs/48065705978) passed the actual credential preflight and created Linear COD-538, GitHub issue #178 and Draft PR #179. This verifies that creation path, not every token permission or future validity.

On 2026-12-07, [shared-protected-branches](https://github.com/codingnanyong/blog-draft/rules/28937141) was activated and its effective rules were verified through the API for both branches. The configuration is [shared-branch-rules.json](../../.github/shared-branch-rules.json). It requires PRs, prevents force pushes and deletion, requires resolved review threads, and requires up-to-date `validate`, `validate-flow`, and `apply-metadata` checks from GitHub Actions. There are no bypass actors. The required approval count is zero for solo operation; agents still need user approval to merge. Editing the JSON does not update remote settings.

This document and `CODEOWNERS` do not activate remote protections. Check the repository settings for:

- Required PRs, restricted force pushes/deletions on `main` and `develop`, and required `PR policy` and `Repository checks` validation jobs.
- Availability and activation of secret scanning and push protection. Revoke/rotate exposed keys before removing them.
- Review of automation/policy changes listed in `.github/CODEOWNERS`. A solo author cannot approve their own PR; choose review requirements that fit the actual workflow.
- App installation and secret registration, or renewal of a repository-scoped expiring `GH_PAT`. Code changes alone do not repair an invalid credential.
- Action SHA updates reviewed through `feat/*` after upstream verification. Check branch/issue policy compatibility before enabling automated dependency PRs.

Next, prioritize separating tracker reads from writes, previewing planned changes (`dry-run`), and validating publish transitions. The legacy `publish` helper marks the parent and Sprint complete together; use the existing publish-followup preflight before invoking it.

## Writing guide

Start a new post by copying `templates/shared-post-template.ko.md` (for Velog) and `templates/shared-post-template.en.md` (for Medium). The front matter includes:

- `title`, `description`, `tags`
- `date` (YYYY-MM-DD), `status` (`draft` → updated after publishing)

Use the shared templates and `.agents/rules/shared-series-voice.md` for the body. Open with a cover and an unheaded introduction connecting the previous observation to this topic, place the `01` encounter image, then continue in this order:

1. **Specimen info** — dex number, game-confirmed name and trait
2. **First impression** — the initial impression and questions to observe
3. **Observation 1, 2, …** — as many questions as needed, with mental models, examples and results
4. **Summary** — key observations and distinctions that are easy to confuse
5. **Codigdex note** — what changed in the understanding, any confirmed next topic, and the registration line
6. **Registration image** — last in the article, with the final body-image number

Link supporting sources near the relevant explanation; a separate References section is optional. Medium manuscripts use no Markdown or HTML tables: convert Korean tables to lists preserving every item and its meaning. Add as many explanatory images as needed and number them in reading order. The table restriction does not apply to internal documentation or literal code examples.

## Series & title convention

A multi-week series states its series number in the title, e.g. `Codigdex #01 — Starting the Codigdex`. One `#number` represents one "chapter" (topic) spanning several weeks, and each week observes one dex-numbered specimen such as `NO.001` and registers it at the end of the post. See [Roadmap / series plan](ROADMAP.md) for how a series is run.

## Image rules

- Images are prepared separately, then committed together under an `images/` folder.
- Use PNG as the default image format.
- Keep the Korean base image and its composition-matched English localization in the same `images/` folder, adding the `.en.png` suffix to the English filename.
- Write a short lead-in sentence before each image to keep the prose connected.
- Always verify the committed files aren't corrupted (e.g. check the PNG signature) after pushing.
