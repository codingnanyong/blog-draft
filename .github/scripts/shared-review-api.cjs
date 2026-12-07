"use strict";

// Read-only GitHub transport shared by review routing and PR audits.
const policy = require("./shared-review-policy.cjs");

async function pullContext(github, repo, number) {
  const { data: pr } = await github.rest.pulls.get({ ...repo, pull_number: number });
  const refs = policy.issueReferences(pr);
  let issue = null;
  if (pr.base.ref !== "main" && refs.issueNumber) {
    try {
      ({ data: issue } = await github.rest.issues.get({ ...repo, issue_number: refs.issueNumber }));
    } catch (error) {
      if (error.status !== 404) throw error;
    }
  }
  return { pr, issue, errors: policy.validateLinks(pr, issue, `${repo.owner}/${repo.repo}`) };
}

async function filesFor(github, repo, number) {
  return github.paginate(github.rest.pulls.listFiles, { ...repo, pull_number: number, per_page: 100 });
}

function requireCompleteFiles(pr, files) {
  if (Number.isInteger(pr.changed_files) && files.length < pr.changed_files) {
    throw new Error("GitHub returned an incomplete changed-file list; review routing is unverified");
  }
}

async function runsFor(github, repo, sha) {
  return github.paginate(github.rest.actions.listWorkflowRunsForRepo, { ...repo, head_sha: sha, per_page: 100 });
}

async function contentWorkflowReady(github, context, pr) {
  const { data: repository } = await github.rest.repos.get(context.repo);
  const read = ref => github.rest.repos.getContent({ ...context.repo, path: policy.CLAUDE_WORKFLOW, ref });
  try {
    const [head, base] = await Promise.all([read(pr.head.sha), read(repository.default_branch)]);
    if (typeof head.data.sha !== "string" || typeof base.data.sha !== "string") {
      throw new Error("Claude workflow identity could not be verified");
    }
    return head.data.sha === base.data.sha;
  } catch (error) {
    if (error.status === 404) return false;
    throw error;
  }
}

async function claudeReview(github, repo, pr, runs, excludeRunId) {
  const candidates = policy.newestRuns(runs).filter(run => run.id !== Number(excludeRunId)
    && run.head_sha === pr.head.sha && policy.workflowPath(run) === policy.CLAUDE_WORKFLOW
    && run.event === "pull_request" && run.pull_requests?.some(item => item.number === pr.number));
  for (const run of candidates) {
    if (run.status !== "completed") return { state: "pending", detail: "Claude workflow is running" };
    if (["failure", "timed_out", "action_required"].includes(run.conclusion)) return { state: "failed", detail: run.conclusion };
    if (run.conclusion !== "success") continue;
    const jobs = await github.paginate(github.rest.actions.listJobsForWorkflowRun,
      { ...repo, run_id: run.id, filter: "latest", per_page: 100 });
    if (jobs.some(job => ["review", "Claude content review"].includes(job.name) && job.conclusion === "success"
      && job.steps?.some(step => step.name === "Verify completed content review" && step.conclusion === "success"))) {
      return { state: "completed", detail: "Content review job succeeded on current commit" };
    }
    // A successful workflow with a skipped review job is not a review. A later
    // deduplicated run may, however, point back to an earlier completed review.
  }
  return { state: "missing", detail: "No successful content review on current commit" };
}

async function classify(github, context, core) {
  const { data: pr } = await github.rest.pulls.get({ ...context.repo, pull_number: context.payload.pull_request.number });
  if (pr.head.repo?.full_name !== `${context.repo.owner}/${context.repo.repo}`
    || pr.head.sha !== context.payload.pull_request.head.sha) {
    core.setOutput("review", "false");
    core.info("Skipped an outside-repository or superseded PR event");
    return;
  }
  const files = await filesFor(github, context.repo, pr.number);
  requireCompleteFiles(pr, files);
  const scope = policy.classifyFiles(files);
  let reviewed = false;
  let workflowReady = true;
  if (scope.content && !pr.draft) {
    workflowReady = await contentWorkflowReady(github, context, pr);
    if (!workflowReady) core.info("Content review pending: Claude workflow must first match the default branch; no review is claimed");
    const previous = await claudeReview(github, context.repo, pr, await runsFor(github, context.repo, pr.head.sha), context.runId);
    reviewed = previous.state === "completed";
  }
  core.setOutput("review", String(scope.content && !pr.draft && workflowReady && !reviewed));
  core.setOutput("head_sha", pr.head.sha);
  core.setOutput("scope", scope.scope);
  core.info(`Scope=${scope.scope}; draft=${pr.draft}; current-commit content review=${reviewed}`);
}

async function inspect(github, repo, number) {
  const snapshot = await pullContext(github, repo, number);
  const { pr } = snapshot;
  if (pr.state !== "open" || pr.head.repo?.full_name !== `${repo.owner}/${repo.repo}`) return null;
  const [files, runs, comments] = await Promise.all([
    filesFor(github, repo, number), runsFor(github, repo, pr.head.sha),
    github.paginate(github.rest.issues.listComments, { ...repo, issue_number: number, per_page: 100 }),
  ]);
  requireCompleteFiles(pr, files);
  const scope = policy.classifyFiles(files);
  const claude = scope.content ? await claudeReview(github, repo, pr, runs) : { state: "not-required", detail: "No content changes" };
  const codex = policy.codexReview(comments, pr.head.sha);
  const checks = policy.CHECK_WORKFLOWS.map(([name, path]) => ({ name, ...policy.workflowState(runs, path, pr.head.sha) }));
  const report = { ...snapshot, scope, claude, codex, checks };
  const { data: latest } = await github.rest.pulls.get({ ...repo, pull_number: number });
  report.state = latest.head.sha !== pr.head.sha || latest.state !== "open"
    ? "superseded" : policy.readiness(report);
  return report;
}

module.exports = { pullContext, filesFor, runsFor, contentWorkflowReady, claudeReview, classify, inspect };
