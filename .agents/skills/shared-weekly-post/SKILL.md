---
name: shared-weekly-post
description: Draft a week's Codigdex post (Korean first, then English), from topic confirmation through Drive backup and push. Use when the user gives or confirms the week's topic or asks to write/revise a weekly draft.
---

# Weekly post

Rules that apply throughout: `.agents/rules/shared-series-voice.md`, `shared-post-files.md`, `shared-authority.md`.

1. **Confirm the topic.** The user supplies or confirms it. Read the roadmap row in `docs/kor/ROADMAP.md` for the chapter, week, and publish Monday.
   - **Reuse the recurring Linear issue.** Follow `.agents/rules/shared-tracking.md`: find the automatically generated weekly parent (even if titled `N주차`), update its title and description for this week's confirmed topic, and use its existing six sub-issues. Keep that parent's `COD-<n>` for the feature branch; do not create a replacement weekly issue.
   - **Own milestone organization.** Linear creates the issue structure; the agent organizes it. At a confirmed topic/chapter transition, find and reuse the exact topic milestone or create it if missing, using the final publish Monday as its target. In later weeks, reuse that same milestone and verify the saved weekly-parent link. If the recurring issue is missing, investigate and report it rather than provisioning a substitute without a separate user instruction.
   - **Match topic and week.** Assign that parent to the chapter/topic milestone, register its ID in `.github/shared-chapters.json`, and give the matching Notion Sprint that week's concept, specimen, scope and deliverables. Check both roadmaps. A topic milestone spans all its weeks; its deadline must not be used to guess a PR's chapter.
2. **Look up the specimen.** Take the stage's `dexNumber` and name from the game repo (`github.com/codingnanyong/codigdex`; the files per chapter are listed in `shared-series-voice.md`).
3. **Read before writing.** Read `docs/kor/WORKFLOW.md`, `templates/shared-post-template.ko.md`, `templates/shared-post-template.en.md`, and the most recent post in the same chapter (both languages) for structure and continuity. Read `posts/2026/09/#001_git/index.ko.md` for voice, and the `Natural prose` section of `shared-series-voice.md`.
   - **Ask for real material.** Before drafting, ask the user for one or two real moments with this topic (what confused them, where they met it). Do not block on it: with no answer, draft without personal anecdotes.
4. **Create the folder.** Create `posts/YYYY/MM/#NNN_<slug>/` from the templates and set `date` to the publish Monday and `status: draft`.
5. **Korean draft first** (`index.ko.md`). Write the mental model before commands; end with the registration section. Then make a separate prose pass: read the draft start to finish against `Natural prose`, and delete or rewrite every sentence that breaks it. Do this before localizing.
6. **English localization** (`index.en.md`). Keep the same structure, code, and image sequence, but write natural English sentences instead of mirroring the Korean ones, and give it its own prose pass. Medium manuscripts must not use Markdown or HTML tables: convert Korean tables to bulleted lists while preserving every item and its meaning. Keep actual code examples unchanged. The English template carries the same restriction.
7. **Check accuracy.** Verify every command and technical claim, and do not invent experiences. Recheck any claim the prose pass shortened.
8. **Images.** Run the `shared-weekly-images` skill: thumbnail and the four role images per language, plus explanatory images wherever they improve readability, numbered in reading order.
9. **Review.** In Claude Code, delegate a mechanical check to the `claude-post-checker` agent; in Codex, run the same checklist directly or through an available subagent. Fix the findings, then hand the draft to the user for review.
10. **After the user approves it for GitHub:**
    - Back up `index.ko.md` / `index.en.md` to Drive as plain Markdown (see `shared-post-files.md`), and ask the user to drag `images/` over.
    - Commit on `feat/cod-<week parent n>-<slug>`.
    - Push only with the user's go-ahead. The push creates the Draft PR.
11. **After the draft PR merges:** reopen the week's Linear parent to In Progress and mark finished sub-issues Done (see `.agents/rules/shared-tracking.md`).
