# Linear, Notion, and Slack tracking

## Scope

Linear team `COD` cycles and the Notion Sprint Tracker are shared with other projects (the Codigdex game, 부산 IMD). In this repo, look only at Linear project **블로그 자동발행** and Notion rows named `블로그 자동발행 · Sprint …`. Do not report, move, or change the other projects' items.

## Linear

- **Ownership.** Linear's recurring template creates the weekly parent and six standard sub-issues. The agent owns the topic/milestone organization at weekly drafting and handoff: read the confirmed roadmap, identify that existing weekly instance, fill in its week/concept/specimen/scope, assign the correct topic milestone, and reconcile the matching Sprint and roadmap. Do not wait for the user to name or assign the milestone each week, and do not add a second issue-creation automation.
- **At a topic transition.** Search this blog project's milestones by the exact chapter number and topic before creating anything. Reuse the matching milestone when present; create a missing milestone only for the newly confirmed topic, with its final publish Monday as the target date. Link the existing weekly parent and verify its saved `projectMilestone`. Later weeks within the same topic reuse that milestone: variables → functions → events does not create three milestones. Do not pre-create milestones for tentative future chapters.
- **Topic milestone, weekly Sprint.** Use one project milestone per chapter/topic, e.g. `코딩 도감 #04 JavaScript`, shared by its weekly parents. Each Sprint names its global week, chapter, weekly concept and specimen, and describes that week's scope, deliverables, dates and six execution stages. Variables, functions and events are separate weekly Sprints within JavaScript; never turn each weekly concept or process stage into another chapter milestone. Keep completed historical parents and their status/history intact when repairing milestone associations.
- **Reuse the automatically recurring weekly issue.** Before starting a week's work, find that week's parent created from the recurring template in project **블로그 자동발행**, including a placeholder title such as `N주차`. Update that existing issue's title and description with the confirmed week, topic, and scope, and manage progress through its existing six sub-issues. Preserve its issue ID and history; never create a replacement parent or duplicate sub-issues just because the title is still a placeholder. If the weekly issue is missing or multiple candidates exist, resolve which recurring issue to use before creating anything.
- Each week is one parent issue plus six standard sub-issues: 주제 선정 / 초안 작성 (Claude) / 사용자 검토 & 피드백 반영 / GitHub 반영 (feat 브랜치 → PR) / PR 병합 (develop) / Velog·Medium 발행 & 로그 업데이트. They come from the team template **주간 포스트 (코딩 도감)** through a recurring issue.
- Cycles are one week, starting Monday 00:00 KST. The weekly parent belongs to the cycle in which its draft is written. The publish sub-issue finishes in the next cycle.
- **Merge is not publish.** Merging the draft PR auto-closes the week's parent through Linear's GitHub integration while the post is still unpublished. Reopen the parent to In Progress and leave `Velog·Medium 발행 & 로그 업데이트` at Todo until the user reports publication.
- The free plan caps active issues at 250. Finished issues auto-archive after one month.
- **Missing recurring instance:** List the entire blog project with `includeArchived: true` and inspect placeholder parents and their children; title search and the recurring settings' linked-instance count can omit deleted issues. Check exact issue details and UI history to distinguish archived from deleted records. Restore and reuse an existing matching parent with its six children, preserving IDs. If no matching instance exists, report the missing recurring instance instead of creating a substitute; creating a weekly issue requires a separate explicit instruction. Record any recovery and reconcile later instances before starting duplicate work. Do not change the recurring schedule or add another creation workflow based on an unverified cause. Keep the ongoing blog project In Progress and the Notion project's current Sprint reference up to date.
- API access: `LINEAR_API_KEY` in the local `.env` (GraphQL at `https://api.linear.app/graphql`).
- If the local tracker helper returns HTTP 401, use the connected Linear/Notion tools for the authorized workflow rather than retrying the stale credential or printing `.env`. A returned `archivedAt` can also describe a deleted issue: verify the UI history and restore the original parent/children before proceeding; never replace that issue pair.

## Notion Sprint Tracker

- Database `72756ff399a8827694c20166e4c780e8`. One row per week, named `블로그 자동발행 · Sprint 0N — 코딩 도감 #NN: <topic>`.
- `Status` (Planned / In Progress / Completed / Delayed) and `Completion %` (0–1) are **not synced** from Linear. Write them by hand: `Completion %` = done sub-issues / 6.
- API access: `NOTION_API_KEY` in `.env`, `Notion-Version: 2022-06-28`.

## Slack and Drive

- Merge notifications go to Slack **#codigdex-blog**. If a message landed there, delivery worked, and a missing ping is a notification setting.
- Drive backups: `My Drive/Developer/Project/codigdex-blog/<YYYY>/<MM>/<post folder>/`.

## After the user reports a post published

When the user accepts a draft for future manual publication, update the existing weekly issue's template title and scope, record completed preparation sub-issues, and create or update the matching Notion Sprint with its Project Record relation. Reflect the same readiness in both roadmaps. Keep the parent In Progress and publication Todo until publication is reported; keep the merge sub-issue open until the PR is actually merged. Compute Notion completion from the six standard sub-issues, and record any scheduled-date mismatch without guessing the actual publication date.

Run the `shared-publish-followup` skill in the same turn. It covers Linear, Notion, the Git status flip, the chapter tag and milestone, and the branch check.

## Reconciliation at GitHub and weekly handoffs

- A successful push is not the end of the weekly workflow. In the same handoff, reconcile the six existing Linear children, the Notion Sprint properties AND body, the project's current-Sprint text, and both roadmaps against actual evidence.
- Record the initial draft PR and later correction PRs separately. A merged initial draft can complete its standard merge task while a later correction remains OPEN; explicitly list that outstanding PR in Linear and Notion. Never describe that follow-up as merged based on the earlier PR.
- In cross-service tracking notes, link GitHub issues and PRs with their full repository URLs. Bare `#<number>` references can resolve to a different project's repository; check the rendered link and keep blog records pointed at `codingnanyong/blog-draft`.
- Calculate completion from the six current child states. Never leave an old 2/6 narrative after completed review, upload or merge work, and never mark publication complete without the user's report.
- Publication can precede the draft PR merge. In that case, mark the publication child Done, keep the merge child Todo and the parent/Sprint In Progress, and report 5/6 rather than 100%. Use the legacy `shared-tracker.py publish` helper only after verifying all other standard children are Done; its unconditional parent/100% update is not suitable for an unmerged draft. A successful issue update with `archivedAt` still set is not proof of restoration: verify normal UI visibility and restore the original parent and children when needed.
- At a new week, find the existing Sprint using the Sprint Tracker data source before creating one; title search alone is insufficient. Reuse it or create the missing row with its Project Record relation, and update the project's current-Sprint text in the same handoff.
- Replace the next recurring parent's placeholder with the confirmed roadmap week/topic and its chapter milestone. A future Notion Sprint stays Planned with actual child completion (normally 0/6); do not advance the current-Sprint pointer or create placeholder post folders before that week's work starts. Register the parent's chapter in `.github/shared-chapters.json` alongside both roadmaps. Keep the recurring schedule and other projects' shared cycles unchanged.

- At closeout, also compare published frontmatter and roadmap headings/rows with tracker completion. A correction existing only on an unpushed branch is still pending delivery; report its local and remote state separately.
