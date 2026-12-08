"use strict";

const { inspect } = require("./shared-review-api.cjs");
const { renderReport } = require("./shared-review-policy.cjs");

async function targetPrs(github, context) {
  const payload = context.payload;
  const repository = `${context.repo.owner}/${context.repo.repo}`;
  async function openTargets(numbers, expectedSha) {
    const targets = [];
    for (const number of [...new Set(numbers)]) {
      if (!Number.isSafeInteger(number) || number < 1) throw new Error("Invalid PR number");
      let pr;
      try {
        ({ data: pr } = await github.rest.pulls.get({ ...context.repo, pull_number: number }));
      } catch (error) {
        if (error.status === 404) continue;
        throw error;
      }
      if (pr.state === "open" && pr.head.repo?.full_name === repository
        && (!expectedSha || pr.head.sha === expectedSha)) targets.push(number);
    }
    return targets;
  }
  if (payload.pull_request) return openTargets([payload.pull_request.number]);
  if (payload.issue?.pull_request) return openTargets([payload.issue.number]);
  if (context.eventName === "workflow_dispatch") {
    const value = String(payload.inputs?.pr_number || "");
    if (!/^[1-9]\d*$/.test(value)) throw new Error("pr_number must be a positive integer");
    return openTargets([Number(value)]);
  }
  const run = payload.workflow_run;
  if (!run || run.head_repository?.full_name !== `${context.repo.owner}/${context.repo.repo}`) return [];
  const linked = (run.pull_requests || []).map(pr => pr.number);
  if (linked.length) return openTargets(linked, run.head_sha);
  const prs = await github.paginate(github.rest.pulls.list, {
    ...context.repo, state: "open", head: `${context.repo.owner}:${run.head_branch}`, per_page: 100,
  });
  return prs.filter(pr => pr.state === "open" && pr.head.repo?.full_name === repository
    && pr.head.sha === run.head_sha).map(pr => pr.number);
}

async function resolve({ github, context, core }) {
  const numbers = await targetPrs(github, context);
  core.setOutput("prs", JSON.stringify(numbers));
  if (!numbers.length) {
    core.summary.addRaw("No open same-repository PR at the event commit to audit.\n");
    await core.summary.write();
  }
}

async function run({ github, context, core, number }) {
  if (number !== undefined && (!Number.isSafeInteger(number) || number < 1)) throw new Error("Invalid PR number");
  const numbers = number === undefined ? await targetPrs(github, context) : [number];
  if (!numbers.length) core.summary.addRaw("No open same-repository PR to audit.\n");
  for (const number of numbers) {
    const report = await inspect(github, context.repo, number);
    if (report) core.summary.addRaw(renderReport(report));
    else core.summary.addRaw(`PR #${number} is closed or outside the supported repository scope.\n`);
  }
  await core.summary.write();
}

module.exports = { targetPrs, resolve, run };
