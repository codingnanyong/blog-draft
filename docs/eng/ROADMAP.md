# Roadmap / Series Plan

## The "Codigdex" series concept

Like a Pokédex, each series (`#number`) is one technology **chapter**. Each week within a chapter observes a distinct specimen such as `NO.001` or `NO.002`, then formally registers that specimen in the Codigdex at the very end of the post. The final week registers its own specimen and also marks the whole chapter complete.

> **Week count follows specimen count.** Each week registers one specimen, so a chapter with five specimens runs five weeks. See [Criteria for picking the next chapter](#criteria-for-picking-the-next-chapter) for details.

Chapter order follows the dex numbers of the user's game, [codigdex](https://github.com/codingnanyong/codigdex) (decided 2026-11-02). The earlier plan moved Data Engineering chapters forward starting from `#03` Docker; the series now follows the game: `#01` Git → `#02` Linux → `#03` HTML/CSS → `#04` JavaScript. Docker is `#11` and data pipelines are `#18`. The user works as a Data Engineer, and that experience becomes material when the matching chapter arrives.

## #01 — Git (5-week breakdown)

| Week | Topic | Publish Date | Linear | Status |
| --- | --- | --- | --- | --- |
| Week 1 | Git basics — first encounter | 2026-09-03 | COD-41 | Published |
| Week 2 | Git branching and merging | 2026-09-07 | COD-42 | Published |
| Week 3 | Undoing changes & merge conflicts | 2026-09-14 | COD-53 | Published |
| Week 4 | Remote repositories & rebase | 2026-09-21 | COD-54 | Published |
| Week 5 | Collaboration workflow (wrap-up) | 2026-09-28 | COD-55 | Published |

Each week follows the same process defined in [Git branch strategy](GIT_WORKFLOW.md) and [Content & publishing workflow](WORKFLOW.md). NO.001 through NO.005 are registered individually at the end of their respective posts; once week 5 is registered, the Git chapter is complete and the series moves on to the next chapter, `#02` Linux.

## #02 — Linux (5-week chapter, published)

The user has picked Linux as the chapter after Git. The user's separate game project, [codigdex](https://github.com/codingnanyong/codigdex), sets `CH.01 Git → CH.02 Terminal · Linux` as the **junior common path** for every role, and leaves Docker out of that common path because containers are much easier to learn once you understand the terminal, processes, and networking. So that the blog shares the same common foundation, Linux takes the `#02` slot. Following the game's CH.02 Lv.1–Lv.5 stages, the blog observed NO.006–NO.010 and published all five weeks in both languages.

| Week | Topic | Publish Date | Linear | Status |
| --- | --- | --- | --- | --- |
| Week 1 | Linux basics — first encounter (shell & terminal, `pwd`/`ls`/`cd`) | 2026-10-05 | COD-343 | Published |
| Week 2 | Paths & files (absolute/relative paths, `mkdir`/`cp`/`mv`/`rm`/`find`) | 2026-10-12 | COD-350 | Published |
| Week 3 | Permissions & users (`rwx`, `chmod`/`chown`, `sudo`) | 2026-10-19 | COD-360 | Published |
| Week 4 | Pipes & processes (`\|`/`>`/`>>`, `ps`/`top`/`kill`, background jobs) | 2026-10-26 | COD-369 | Published |
| Week 5 | The kernel & the OS (kernel, system calls, boot, `systemctl`, wrap-up registration) | 2026-11-02 | COD-402 | Published |

The user reported Week 1 (NO.006) published on both Velog and Medium. PR #124 includes the Korean and English posts, five images per language, and updated Git registration cards. The date remains 2026-10-05, the Monday of the publication week; publication on both platforms was reported on 2026-10-08. The user reported Week 2 (NO.007) published on both Velog and Medium on 2026-10-13. PRs #127, #128, and #130 include the Korean and English posts with seven images per language (thumbnail, 01–04, and explanatory 05–06); the date remains 2026-10-12, the Monday of the publication week. The user reported Week 3 (NO.008) published on both Velog and Medium on 2026-10-19. The `feat/cod-360-permissions-users` PR includes the Korean and English posts with eight images per language (thumbnail, 01–04, and explanatory 05–07); the date is 2026-10-19, the publication Monday itself. Weeks 4–5 also used the existing recurring issues and Notion sprints to complete publication and repository delivery.

The user confirmed Week 4 from the roadmap on 2026-10-26. Recurring issue COD-369 and its six standard sub-issues were automatically created on 2026-10-20 at 00:32 KST, then deleted at 08:33 KST that day. The original parent and children were restored and reused. The initial record for drafting Cycle 8 (2026-10-26–11-01) was 2/6; COD-369 and all six standard sub-issues are now Done. Actual Claude Code authored the Korean and English drafts; Codex generated, inspected, and linked eight images per language, sixteen total. The user reported both Velog and Medium published on 2026-10-26, the same as the planned date. The roadmap retains 2026-10-26 as the existing planned publication date and records that it overlaps the drafting start week. PR #140 (develop), PR #141 (main), and the user’s publication report confirm all 6/6 steps complete.

Week 5 (NO.010) uses the existing recurring issue COD-402. Actual Claude Code wrote the Korean and English articles; Codex generated, inspected, and linked seven images per language, fourteen total. The user reported both Velog and Medium published on 2026-11-02, matching the planned publication date. Both articles are `status: published`. Deliverables are in `posts/2026/11/#010_kernel-os/`. Checks confirmed nineteen matching code blocks, matching heading structures, and valid image paths. The final NO.010 registration card completes the Linux chapter at 5/5.

## #03 — HTML/CSS (weeks 1–5 published)

On 2026-11-02 the user decided to take every chapter after Linux (`#02`) in the game's dex-number order. NO.011–015, the numbers after NO.010, are the specimens of the game's `ch03.html-css`. On 2026-11-07 the user confirmed semantic HTML for the next post. Week 1 is published. On 2026-11-13 the user also confirmed week 2, the box model; Codex prepared both drafts and six selected images per language. On 2026-11-23 the user confirmed week 3, the cascade; Codex prepared both drafts and six selected images per language. The user confirmed NO.013 published on both Velog and Medium that day. The user's 2026-11-30 request started week 4, media queries; the user reported publication complete that day. The user confirmed week 5, accessibility, on 2026-12-07 and reported both Velog and Medium published the same day.

| Week | Dex number · specimen | Topic | Publish Date | Linear | Status |
| --- | --- | --- | --- | --- | --- |
| Week 1 | NO.011 Structure Sprout | HTML/CSS basics — first encounter (semantic HTML) | 2026-11-09 | COD-441 | Published |
| Week 2 | NO.012 Style Shell | The box model | 2026-11-16 | COD-470 | Published |
| Week 3 | NO.013 Cascade Weaver | The cascade (specificity and source order) | 2026-11-23 | COD-477 | Published |
| Week 4 | NO.014 Breakpoint Knight | Media queries | 2026-11-30 | COD-484 | Published (6/6) |
| Week 5 | NO.015 Responsive Layout Paladin | Accessibility (wrap-up registration) | 2026-12-07 | COD-501 | Published (6/6) |

For week 1 (NO.011), the user reported both Velog and Medium published on 2026-11-13. The final drafts reviewed with Claude and eight selected images per language are published; both manuscripts now use `status: published`. The date remains 2026-11-09, the Monday of the publication week. The report date is recorded separately; the exact day of publication has not been asserted.

Week 2 (NO.012) reuses recurring parent COD-470 and its six standard children. UI history confirmed creation and deletion on 2026-11-10; the original parent and children were restored on 2026-11-13. The recurrence schedule was left unchanged. Drafting is in Cycle 10 (Nov 9–15), publication is planned for Nov 16, and the 2026-11-23 reconciliation records 5/6 standard steps complete, including the initial draft merges in PR #155 (develop) and #156 (main). Later on 2026-11-23 the user confirmed both Velog and Medium published, completing all 6/6 standard steps. The report date is recorded separately; the manuscript date remains 2026-11-16, the Monday of the publication week. Game-faithful image correction PR #157 was merged into develop and synced to main through PR #162. Updating images on the publication sites is separate from repository delivery.

Week 4 (NO.014) reuses recurring parent COD-484 and its six standard children (COD-485–490). Codex prepared both drafts and six selected images per language on `feat/cod-484-media-queries`. The post covers viewports, mobile-first layouts, overlapping width conditions, and the cascade. Chrome checks passed at 320, 639, 640, 800, 959, 960, and 1280px, including source-order and specificity changes and long-string wrapping. A 2026-11-30 review with Claude fixed the `min-width: 0` explanation, two links, and a Korean particle, and replaced the `01` encounter image with a `.v2.png` whose field-guide pages no longer show scribbled pseudo-text. After the user's approval, the manuscripts were backed up to Drive and commit `0e852b3` was pushed to open Draft PR #168. The user reported blog publication complete that day; both manuscripts use `status: published`. The date remains 2026-11-30, the publication week's Monday; publication times and URLs were not supplied.

On 2026-12-01, the user approved pushing publication-status commit `7130bb8` and merging PR #168 into develop (merge commit `0af99b0`). All six standard children—topic, drafting, review, GitHub upload, merge, and publication—are Done. The deleted parent and children were restored that day with their original IDs and history, and the API confirmed `archivedAt=null` for all seven. Both Drive Markdown backups were updated to the published manuscripts. Notion Sprint 14 remains linked to the project and records the six completed standard steps. Follow-up roadmap closeout and main synchronization use the same COD-484 PR flow. Drafting Cycle 13 (Nov 30–Dec 6 KST) and the publication report overlap on that week's opening Monday.

Week 5 (NO.015) reuses recurring parent COD-501 and children COD-502–507. Codex prepared Korean and English drafts and six images per language (twelve total) in `posts/2026/12/#015_accessibility/`. Both manuscripts are `status: published` (date 2026-12-07). Topics include roles and names, keyboard focus, label and alt, contrast, enlargement and reflow. Five identical code blocks, matching heading structure, description length, PNG signatures and relative paths, and example color contrast were checked. Actual keyboard, zoom, narrow-viewport and assistive-technology checks remain incomplete because the browser tool connection failed.

On 2026-12-07 the user reviewed the Korean bold-span and keyboard-check wording fixes, and the English key table became a list for Medium. The user reported publication on both Velog and Medium that day. At the user's request, PR #174 was subsequently merged into develop (04a0bb0). Existing COD-501 and all six standard children COD-502–507 are Done; Notion Sprint 15 is closed as Completed / 100% (6/6). Publication preceded GitHub delivery.

Linear UI history showed that the original records were generated on 2026-12-01 at 00:01 KST and deleted at 07:41 KST. Restore recovered the parent and all six children together; API reads confirmed `archivedAt=null` for all seven. IDs, history and the recurring schedule were preserved. The matching Drive folder contains both Markdown backups and twelve images; image names and sizes were compared with local files.

For PR #174's final head, PR policy, metadata, the actual Claude review and GitGuardian succeeded, and the structured Codex review completed with no unresolved findings. The automatic PR preparation job failed because the stored `GH_PAT` returned authentication HTTP 401. On 2026-12-07 the user renewed the secret; both the initial attempt and rerun of validation run #88 authenticated successfully and found the existing PR. These checks created no issues or PRs and do not establish write permissions. Drafting Cycle 14 (2026-12-07–13) and publication on 2026-12-07 overlap on the week's opening Monday. PR #175 tracks main synchronization of the manuscripts and automation. The HTML/CSS chapter tag and Release remain separate pending steps.

## #04 — JavaScript (weeks 1–2 published)

The JavaScript chapter also follows the game's dex order, registering one specimen per week. On 2026-12-21 the game repository (`8d74fef`) files `careerRegionMonsters.ts`, `careerMonsterNames.ts`, and `careerMonsterQuizzes.ts` reconfirmed the five `ch04.javascript` specimens and the concept order Variable → Function → Event → Promise → async/await. Week 3 now covers listener registration, event objects, bubbling, default behavior, and listener removal, with drafting and review complete. Detailed topics for weeks 4–5 are confirmed with the user as each week starts.

| Week | Dex number · Specimen | Topic | Planned publication | Linear | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | NO.016 Script Spark | First JavaScript encounter — variables, let and const | 2026-12-14 | COD-522 (6/6) | Published (6/6) |
| 2 | NO.017 Callback Fox | Functions — definitions, calls, inputs, returns, and callbacks | 2026-12-21 | COD-575 (6/6) | Published (6/6) |
| 3 | NO.018 Event Spark | Events — registration, bubbling, and default behavior | 2026-12-28 | COD-608 | Review approved · Draft PR stage |
| 4 | NO.019 Promise Seer | Promise | 2027-01-04 | — | Planned |
| 5 | NO.020 Async Oracle | async/await (chapter-completing registration) | 2027-01-11 | — | Planned |

Milestones represent technical topics/chapters. The GitHub and Linear milestone `코딩 도감 #04 JavaScript` covers NO.016–020 and is due on 2027-01-11. Sprint 16 covers variables, Sprint 17 functions, and Sprint 18 events, each with its weekly scope and six execution stages. Reuse recurring weekly parents rather than creating a chapter milestone for each week. Week 3 also reuses COD-608 and its six existing children; local draft readiness and external tracker states are recorded separately. PR automation resolves the topic from specimen numbers and weekly-parent mappings in `.github/shared-chapters.json`, never from the nearest deadline.

### Week 1 — NO.016 Script Spark

On 2026-12-14, the user confirmed JavaScript week 1 in roadmap order. The game source identifies NO.016 Script Spark with the Variable concept and the trait "binds a value to a reusable name."

Codex prepared Korean and English drafts with six images per language (twelve total) in `posts/2026/12/#016_variables/`. Topics cover declaration, initialization, reassignment, basic types and strict equality, block scope, and the difference between const reassignment and object-property changes. Both manuscripts are dated for the planned Monday, 2026-12-14. Drafting on that date overlaps the usual previous-week preparation schedule. Six identical code blocks were executed to verify outputs and intentional errors. Image order, relative paths, and PNG signatures were checked. User review feedback was applied on 2026-12-14: the `=` sign in image 02 was redrawn to stay legible at blog width (replaced with `.v3`), the console instructions moved before the first code block, a naming-rules paragraph was added, and the reserved-word example was corrected (`let` → `const` and `if`). Later fixes covered the TDZ, string-conversion, and next-preview wording, and aligned the English headings, alt text, registration line, and summary section with earlier posts. The same day, the user changed the image numbering rule: from NO.016, body images are numbered in reading order and the registration card takes the last number (`04-const-object`, `05-script-spark-registration`). Posts through NO.015 keep their numbering.

On 2026-12-14 the user reported publication on both Velog and Medium. The actual date matches the planned 2026-12-14, and both manuscripts are `status: published`. Publication preceded GitHub delivery.

In Linear, COD-515 (due 12/14) was archived at 08:09 KST on 12/8, and COD-522 was created five minutes later. On 2026-12-14 the user chose to reuse the recurring COD-522 for this week; its title and description were updated. COD-515 and the recurring schedule were left unchanged, and COD-575 (due 12/20) is reserved for the next week. Pushing `feat/cod-522-variables` opened Draft PR #182, and the two Markdown files and twelve PNGs were backed up to Drive.

Later that day, the user requested resuming the stalled PR with Claude collaboration, and PR #182 was marked ready. At final head `06b8df2`, the actual Claude content review and execution verification, Repository checks, PR policy, and metadata succeeded; the structured Codex review also completed without unresolved findings. PR #182 was merged into develop (`81b732b`). Existing COD-523–528 are all Done, completing the six standard steps, and Notion Sprint 16 is Completed / 100%. Closeout PR #184 was also merged into develop (`26253e1`), and PR #183 synced the manuscripts, shared image-numbering rules, and closeout records to main (`0639a4c`). The initial manuscript and subsequent closeout merges remain separate records.

The user then clarified the image rule: generate as many explanatory images as the article needs, with no upper limit; create and place the registration card last in each language; and number body images `01`, `02`, … in reading order. The registration card takes the final number rather than a fixed `04`. Remaining fixed-number wording was removed from the shared image rules, composition registry, and generation skill. This post keeps `04-const-object` followed by `05-script-spark-registration`, with the published manuscripts and image assets unchanged. Posts through NO.015 also keep their existing filenames. This rule clarification is tracked as a follow-up under the existing COD-522.

The user also requested an explicit table restriction for English manuscripts. The shared voice rules, weekly writing skill, and review checklist now require Medium's `index.en.md` and the English template to use no Markdown or HTML tables; Korean tables become bulleted lists preserving every item and its meaning. Internal roadmap tables and literal code examples are outside this restriction. Both templates now follow the established specimen info → first impression → observations → summary → Codigdex note structure, with body images numbered in reading order and the registration card last. The published NO.016 manuscripts and images are unchanged.

On 2026-12-15, a final cross-check removed the generic blog outline still present in Claude's automated review prompt and the Korean/English writing guides. The shared series-voice rules define the current template structure, and the workflow now reads the shared PR content-review checklist and its referenced rules. The checklist distinguishes English table-to-list localization, template image placeholders, confirmed publication status, and actual manuscripts. Workflow permissions, authentication and execution verification are preserved. For a workflow-definition change, the actual Claude review is verified after default-branch delivery by rerunning the original run's classification and dependent review jobs.

### Week 2 — NO.017 Callback Fox

On 2026-12-21, the user confirmed this week's Function topic in roadmap order and later reported publication on Velog and Medium. The game source confirms NO.017 Callback Fox / 콜백 여우, Lv.2, JavaScript learning type, and the trait "performs reusable behavior from inputs." The Korean and English manuscripts are in `posts/2026/12/#017_functions/`, with `status: published` and date 2026-12-21, the publication week's Monday. Drafting and publication fall on the same Monday, overlapping the usual preparation schedule. The existing recurring parent COD-575 (due 12/20) and children COD-576–581 are reused.

Topics cover definitions and calls, parameters, arguments and defaults, output versus return, local scope, function expressions and arrows, and synchronous callbacks. Node.js verified all six identical bilingual code blocks, their outputs and intended errors, plus four additional pitfalls.

Claude's review was applied the same day. In the manuscripts, the parameter-name explanation now uses the `currentCount` → `count` example, and the outer-value example uses `let currentCount`. The text states when a function declaration and a function bound to `const` become callable (the TDZ), and the callback sentence now has a clear subject. The English title now matches the thumbnail: `Functions: Naming Behavior`. An output-versus-return comparison, `04-output-vs-return`, was added to Observation 3, and later images were renumbered `05-callback-flow` and `06-callback-fox-registration`, giving seven images per language (fourteen total). The new 04 uses a `.v2` whose fox matches the other images, English 02 uses an `.en.v2` with balanced labels, and the Korean thumbnail and 03 use `.v2` assets correcting the specimen identity and parameter label; all originals are preserved. After the review, the nine mechanical checks, image paths and PNG signatures, bilingual code parity, and execution results were rechecked.

On 2026-12-21, at the user's request, [draft PR #192](https://github.com/codingnanyong/blog-draft/pull/192) was merged into develop (`648a799`). Topic milestone and weekly Sprint management improvements in [PR #193](https://github.com/codingnanyong/blog-draft/pull/193) also merged into develop (`99b674d`), and [PR #194](https://github.com/codingnanyong/blog-draft/pull/194) delivered them with the manuscripts and images to main (`3ad5fc5`). Each final head passed an actual Claude content review and execution verification, a completed Codex structured review with no unresolved findings, and required CI. [Drive images](https://drive.google.com/drive/folders/1UItHsJkeA8DCHJ6F6SXKNFfcwad6kFp7) holds 19 PNGs (14 active assets and five predecessors); both Markdown files and the images were checked against local sizes and MD5 values. Following the user's publication report, COD-576–581 are all Done and the parent and Sprint 17 close at Completed / 100% (6/6). The publication-status correction and removal of the unnecessary image-production memo are tracked as follow-up work under the same COD-575, separately from the initial draft and management PRs. Final deliverables are the two manuscripts and images; working notes stay out of post folders. Linear automatically creates the weekly issue and its sub-issues; the agent creates or reuses a milestone when the topic changes and organizes the existing weekly issue under it.

### Week 3 — NO.018 Event Spark

Following the user's weekly drafting request on 2026-12-28, Codex prepared the Korean and English manuscripts in `posts/2026/12/#018_events/` and incorporated the user's review and image changes. The name, trait, and appearance were checked against the game source. Building on functions and callbacks, this week covers listener registration versus immediate calls, the event object's `type`, `target`, and `currentTarget`, bubbling, form `submit`, default cancellation versus propagation control, and listener removal with `once`. Both manuscripts remain `status: draft`, with planned publication Monday 2026-12-28. Drafting and review took place on that same Monday rather than in the preceding week.

There are six active images per language, twelve in total. The user composited existing artwork to correct image 04's tail, antenna, and explorer proportions; both manuscripts reference `.v2`, and the two original 04 images remain preserved. Verification confirmed five identical code blocks across languages, eight browser experiments, image paths, and PNG signatures. Commit `85fa172` on `feat/cod-608-events` contains two manuscripts and fourteen PNGs, with committed PNG bytes matching the local files.

On 2026-12-28 the user gave final approval of the manuscripts and asked for them to go to GitHub, so `feat/cod-608-events` is pushed and moves to the Draft PR stage. The Drive manuscript backup and the updates to Linear COD-608, its sub-issues, and Notion Sprint 18 have not been done yet. The user handles merge and Velog/Medium publication.

The user later pointed out that the pixel-art texture had become too smooth, prompting a comparison with the original Git-chapter artwork. Initially, only the two encounter image 01 revisions were linked as `.v2`; this update also corrects the other ten images: the cover, 02, 03, 04, and registration card in both languages. All twelve active images now use the revised coarse pixel clusters and stepped contours. The cover, 01, 02, 03, and 05 use `.v2`; 04 uses `.v3` to preserve the user's earlier composited revision. English versions localize only the lettering of their Korean masters, with registration generated last in each language. All six KO/EN pairs were inspected at 360px display width, including labels, dialogue, trait/stamp spacing, and progress 3/5. No previous file was overwritten or deleted: there are twenty-six PNGs, twelve active and fourteen predecessors. All sixteen PNGs from baseline commit `a228d1e` retain their original bytes; the five code blocks, prose, and `status: draft` also remain unchanged. Commit `a228d1e` already contains the shared image rules, composition guide, and skill changes that keep the original style anchor fixed. This update on `feat/cod-608-events` includes only the ten images, manuscript paths, and both roadmaps; writing-rule and template edits are in a separate commit.

After the image update, the user asked for more natural writing, so the prose in both languages was revised using post 1 as the voice reference. The Observation 5 heading, summary, and Codigdex note changed, and a one-line example of registering with parentheses brings the total to six code blocks per language. The four HTML examples are unchanged and were rerun in Chrome against the text. The same guidance now lives in `Natural prose` in `shared-series-voice.md`, the drafting skill, the checker, and the templates.

## #04 onward — game order (order confirmed, weekly breakdowns confirmed before each chapter)

Blog `#NN` uses the same number as game `CH.NN`, and each week registers one specimen. Publish windows assume every chapter runs 5 weeks with no gaps. Core concepts follow the game's Lv.1–Lv.5 order. Some specimen names don't line up with their topics (for example, NO.054 Registry Carrier's concept is Volume), so recheck them when each chapter starts.

| Chapter | Topic | Dex numbers | Core concepts | Publish window (estimate) |
| --- | --- | --- | --- | --- |
| #04 | JavaScript | NO.016–020 | Variable → Function → Event → Promise → async/await | 2026-12-14 – 2027-01-11 |
| #05 | HTTP/API | NO.021–025 | Request/Response → Status code → Header → REST endpoint → API token | 2027-01-18 – 02-15 |
| #06 | Python | NO.026–030 | Indentation → Collection → Function/Module → Exception → Virtual environment | 2027-02-22 – 03-22 |
| #07 | SQL | NO.031–035 | SELECT/WHERE → Primary key → JOIN → Index → Transaction | 2027-03-29 – 04-26 |
| #08 | Networking | NO.036–040 | IP address → DNS → TCP → Router → Load balancer | 2027-05-03 – 05-31 |
| #09 | Testing | NO.041–045 | Unit test → Assertion → Mock → Integration test → Regression test | 2027-06-07 – 07-05 |
| #10 | Security/Auth | NO.046–050 | Hash → Authentication → Authorization → Input validation → Least privilege | 2027-07-12 – 08-09 |
| #11 | Docker | NO.051–055 | Image → Container → Dockerfile → Volume → Registry | 2027-08-16 – 09-13 |
| #12 | CI/CD | NO.056–060 | Build → Automated test → Pipeline → Deployment → Rollback | 2027-09-20 – 10-18 |
| #13 | Kubernetes | NO.061–065 | Pod → Deployment → Service → ConfigMap/Secret → Autoscaling | 2027-10-25 – 11-22 |
| #14 | Cloud/IaC | NO.066–070 | Resource → State → Plan → Module → Immutable infrastructure | 2027-11-29 – 12-27 |
| #15 | Monitoring | NO.071–075 | Metric → Log → Trace → Alert → SLI/SLO | 2028-01-03 – 01-31 |
| #16 | React | NO.076–080 | Component → Props → State → Hook → Key | 2028-02-07 – 03-06 |
| #17 | Server framework | NO.081–085 | Route → Middleware → Controller → Service layer → Dependency injection | 2028-03-13 – 04-10 |
| #18 | Data pipeline | NO.086–090 | Extract → Transform → Load → Batch/Stream → Data quality | 2028-04-17 – 05-15 |
| #19 | Workflow orchestration | NO.091–095 | DAG → Task → Dependency → Schedule → Retry | 2028-05-22 – 06-19 |
| #20 | Basic statistics | NO.096–100 | Sample → Probability → Distribution → Variance → Inference | 2028-06-26 – 07-24 |
| #21 | Data visualization | NO.101–105 | Chart selection → Scale → Color → Annotation → Visual story | 2028-07-31 – 08-28 |
| #22 | BI tools | NO.106–110 | Metric → Dimension → Semantic model → Filter/Drill → Dashboard governance | 2028-09-04 – 10-02 |
| #23 | Platform & SRE (tier two) | NO.111–115 | Integrating deployment, signals, promises, and incident response | 2028-10-09 – 11-06 |
| #24 | Full stack (tier two) | NO.116–120 | API contracts → Request state → Transactions → Tracing → Integration checks | 2028-11-13 – 12-11 |
| #25 | ML serving (tier two) | NO.121–125 | Sample quality → Feature parity → Evaluation → Inference contracts → Integration checks | 2028-12-18 – 2029-01-15 |
| #26 | MLOps (tier two) | NO.126–130 | Lineage → Training pipelines → Model registration → Drift detection → Retraining | 2029-01-22 – 02-19 |
| #27 | Analytics (tier two) | NO.131–135 | Table grain → Data tests → Metric definitions → Dependencies → Analytical delivery | 2029-02-26 – 03-26 |

### Open-source expeditions (NO.136–173)

After `#27` come the game's expedition chapters `EX.01`–`EX.09`. Each tool is one specimen, for 38 weeks in total; with no gaps that runs 2029-04-02 – 2029-12-17. Their blog chapter numbers and grouping will be decided before they start.

- **EX.01 Hadoop ecosystem**: Hadoop, HDFS, YARN, MapReduce, Hive, HBase, ZooKeeper, Parquet, Avro
- **EX.02 Workflows**: Airflow
- **EX.03 Ingestion & streaming**: Kafka, Kafka Connect, Debezium, Flink
- **EX.04 Lakes & queries**: Spark, Iceberg, Delta Lake, Hudi, DuckDB, Trino
- **EX.05 Quality & lineage**: dbt Core, Great Expectations, OpenLineage, Marquez
- **EX.06 Analytics & visualization**: Superset
- **EX.07 Machine learning**: MLflow, DVC, Feast, scikit-learn
- **EX.08 Platform & observability**: Prometheus, Grafana, OpenTelemetry, OpenTofu, Argo CD
- **EX.09 Applications**: PostgreSQL, Playwright, TanStack Query, Zod

### Real-world material

The user actually uses Airflow, Kafka, and dbt on the job, has implemented a Medallion Architecture on PostgreSQL + TimescaleDB in-house, and migrated infrastructure from Docker to Kubernetes. The order follows the game, and this experience becomes material when the matching chapter arrives. Topics with no matching specimen, such as Medallion Architecture, have no dex number, so whether they become posts outside the regular chapters will be decided then. Other candidate topics such as data modeling, CDC, partitioning, query optimization, and backfill strategy follow the same rule: work them into a related chapter or cover them in a separate post.

## Estimated yearly coverage (rough estimate, not confirmed)

Posts publish weekly on Monday. The estimate below uses the gap-free schedule above, and any skipped week pushes everything after it back. The game's numbers can change during development, so recheck the game repo when each chapter starts.

- **2026**: `#01` Git → `#02` Linux → `#03` HTML/CSS → `#04` JavaScript begins
- **2027**: `#04` JavaScript wraps up → `#05` HTTP/API → `#06` Python → `#07` SQL → `#08` Networking → `#09` Testing → `#10` Security/Auth → `#11` Docker → `#12` CI/CD → `#13` Kubernetes → `#14` Cloud/IaC
- **2028**: `#15` Monitoring → `#16` React → `#17` Server framework → `#18` Data pipeline → `#19` Workflow orchestration → `#20` Basic statistics → `#21` Data visualization → `#22` BI tools → `#23` Platform & SRE → `#24` Full stack → `#25` ML serving begins
- **2029**: `#25` ML serving wraps up → `#26` MLOps → `#27` Analytics → open-source expeditions `EX.01`–`EX.09`
- **Total material**: NO.011 through NO.173 is 163 weeks, about three years.

## Criteria for picking the next chapter

- **Follow the game's dex-number order** — the next chapter is the game chapter holding the number after the last registered one. Blog `#NN` matches game `CH.NN`.
- **Week count follows specimen count** — each week registers one specimen, so a chapter with five specimens runs five weeks.
- **Confirm weekly topics before a chapter starts** — the game's concept order is the default, adjusted with the user to fit the writing.
- **Use job-related experience as material** — it doesn't move a chapter earlier; the matching chapter draws on the user's real experience.

## Where it's tracked

- Linear: a parent issue per week (e.g. COD-42, COD-53-55) plus 6 standard sub-issues
- Notion Sprint Tracker: one sprint per week records its objective, duration, deliverables, and completion from the six standard sub-issues
