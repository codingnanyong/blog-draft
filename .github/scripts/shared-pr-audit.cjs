"use strict";

const { inspect } = require("./shared-review-api.cjs");
const { renderReport } = require("./shared-review-policy.cjs");

async function targetPrs(github, context) {
  const payload = context.payload;
  if (payload.pull_request) return [payload.pull_request.number];
  if (payload.issue?.pull_request) return [payload.issue.number];
  if (context.eventName === "workflow_dispatch") {
    const value = String(payload.inputs?.pr_number || "");
    if (!/^[1-9]\d*$/.test(value)) throw new Error("pr_number must be a positive integer");
    return [Number(value)];
  }
  const run = payload.workflow_run;
  if (!run || run.head_repository?.full_name !== `${context.repo.owner}/${context.repo.repo}`) return [];
  const linked = (run.pull_requests || []).map(pr => pr.number);
  if (linked.length) return [...new Set(linked)];
  const prs = await github.paginate(github.rest.pulls.list, {
    ...context.repo, state: "open", head: `${context.repo.owner}:${run.head_branch}`, per_page: 100,
  });
  return prs.filter(pr => pr.head.sha === run.head_sha).map(pr => pr.number);
}

async function run({ github, context, core }) {
  const numbers = await targetPrs(github, context);
  if (!numbers.length) core.summary.addRaw("No open same-repository PR to audit.\n");
  for (const number of numbers) {
    const report = await inspect(github, context.repo, number);
    if (report) core.summary.addRaw(renderReport(report));
    else core.summary.addRaw(`PR #${number} is closed or outside the supported repository scope.\n`);
  }
  await core.summary.write();
}

module.exports = { targetPrs, run };
