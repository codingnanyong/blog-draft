"use strict";

const { test } = require("node:test");
const assert = require("node:assert/strict");
const policy = require("../.github/scripts/shared-review-policy.cjs");
const api = require("../.github/scripts/shared-review-api.cjs");
const audit = require("../.github/scripts/shared-pr-audit.cjs");

const sha = "a".repeat(40);
const oldSha = "b".repeat(40);
const repo = { owner: "codingnanyong", repo: "blog-draft" };
const repository = "codingnanyong/blog-draft";
function pr(overrides = {}) {
  return { number: 171, state: "open", draft: false, title: "COD-484 content: update post",
    body: "Closes COD-484\nCloses #167", base: { ref: "develop" },
    head: { ref: "feat/cod-484-update", sha, repo: { full_name: repository } }, ...overrides };
}
function mirror(overrides = {}) { return { number: 167, title: "COD-484 content: update post", state: "open", ...overrides }; }
function record(overrides = {}) {
  return { commit_sha: sha, status: "completed", has_any_findings: false, has_unresolved_findings: false, ...overrides };
}
function codexComment(code = record(), security = null, overrides = {}) {
  return { user: { login: policy.CODEX_BOT, type: "Bot" }, updated_at: "2026-12-03T01:00:00Z",
    body: `<!-- codex-review-state:v1 ${JSON.stringify({ code_review: code, security_review: security })} -->`, ...overrides };
}
function run(path = policy.CLAUDE_WORKFLOW, overrides = {}) {
  return { id: 10, head_sha: sha, path, status: "completed", conclusion: "success", event: "pull_request",
    pull_requests: [{ number: 171 }], ...overrides };
}
function reviewedJob() {
  return { name: "Claude content review", conclusion: "success",
    steps: [{ name: "Verify completed content review", conclusion: "success" }] };
}
function fake(options = {}) {
  const calls = [];
  let prReads = 0;
  const endpoint = name => Object.assign(() => {}, { endpoint: name });
  const github = { rest: {
    repos: { get: async () => ({ data: { default_branch: "main" } }),
      getContent: async params => {
        calls.push(["repos.getContent", params]);
        if (options.workflowError) throw options.workflowError;
        return { data: { sha: options.workflowMismatch && params.ref === "main" ? oldSha : sha } };
      } },
    pulls: { get: async params => { calls.push(["pulls.get", params]); if (options.prError) throw options.prError; return { data: options.prSequence?.[prReads++] || options.pr || pr() }; },
      listFiles: endpoint("files"), list: endpoint("prs") },
    issues: { get: async params => { calls.push(["issues.get", params]); if (options.issueError) throw options.issueError; return { data: options.issue || mirror() }; },
      listComments: endpoint("comments") },
    actions: { listWorkflowRunsForRepo: endpoint("runs"), listJobsForWorkflowRun: endpoint("jobs") },
  }, async paginate(method, params) {
    calls.push([method.endpoint, params]);
    switch (method.endpoint) {
      case "files": return options.files || [{ filename: "posts/2026/12/#015_probe/index.ko.md" }];
      case "prs": return options.prs || [];
      case "comments": return options.comments || [];
      case "runs": return options.runs || [];
      case "jobs": return options.jobs?.[params.run_id] || [];
      default: throw new Error("Unexpected API call");
    }
  } };
  return { github, calls };
}
function coreStub() {
  const outputs = {};
  const chunks = [];
  let writes = 0;
  return { outputs, chunks, get writes() { return writes; },
    setOutput: (key, value) => { outputs[key] = value; }, info: () => {},
    summary: { addRaw: value => chunks.push(value), write: async () => { writes++; } } };
}
function context(overrides = {}) {
  return { repo, runId: 99, eventName: "pull_request", payload: { pull_request: pr() }, ...overrides };
}

test("routes content, code and mixed PRs separately", () => {
  assert.deepEqual(policy.classifyFiles(["posts/a/index.ko.md"]), { content: true, automation: false, scope: "content" });
  assert.deepEqual(policy.classifyFiles([".github/workflows/check.yml"]), { content: false, automation: true, scope: "automation" });
  assert.equal(policy.classifyFiles(["docs/kor/PROJECT_STRUCTURE.md", "tests/example.py"]).scope, "mixed");
});

test("a rename out of docs still requires content review", () => {
  assert.equal(policy.classifyFiles([{ filename: "scripts/shared-note.py", previous_filename: "docs/eng/NOTE.md" }]).content, true);
});

test("correct branch and issue pair pass", () => {
  assert.deepEqual(policy.validateLinks(pr(), mirror(), repository), []);
});

test("a weekly branch cannot point to another week's issue", () => {
  const value = pr(); value.head.ref = "feat/cod-999-update";
  assert.match(policy.validateLinks(value, mirror(), repository).join(" "), /Weekly branch/);
});

test("closed mirrors, PR masquerading as issue, and mismatched titles fail", () => {
  for (const issue of [mirror({ state: "closed" }), mirror({ pull_request: {} }), mirror({ title: "COD-999 other" })]) {
    assert.ok(policy.validateLinks(pr(), issue, repository).length);
  }
  assert.ok(policy.validateLinks(pr({ title: "COD-999 content: wrong" }), mirror(), repository).length);
});

test("main sync needs develop in the same repository, not a mirror issue", () => {
  const value = pr({ title: "content: sync", body: "", base: { ref: "main" } }); value.head.ref = "develop";
  assert.deepEqual(policy.validateLinks(value, null, repository), []);
  value.head.repo.full_name = "someone/fork";
  assert.ok(policy.validateLinks(value, null, repository).length);
});

test("human-authored Codex completion markers cannot satisfy review", () => {
  const comment = codexComment(record(), null, { user: { login: "codingnanyong", type: "User" } });
  assert.equal(policy.codexReview([comment], sha).state, "missing");
});

test("review must be completed on the current head SHA", () => {
  assert.equal(policy.codexReview([codexComment()], sha).state, "completed");
  assert.equal(policy.codexReview([codexComment(record({ commit_sha: oldSha }))], sha).state, "stale");
  assert.equal(policy.codexReview([codexComment(record({ status: "in_progress" }))], sha).state, "pending");
});

test("unresolved or malformed review evidence never passes", () => {
  assert.equal(policy.codexReview([codexComment(record({ has_any_findings: true, has_unresolved_findings: true }))], sha).state, "findings");
  assert.equal(policy.codexReview([codexComment({ status: "completed", commit_sha: sha })], sha).state, "unknown");
  assert.equal(policy.codexReview([codexComment(null, null, { body: "<!-- codex-review-state:v1 {invalid} -->" })], sha).state, "unknown");
});

test("a newer pending review supersedes an older completed summary", () => {
  const older = codexComment();
  const newer = codexComment(record({ status: "in_progress" }), null, { updated_at: "2026-12-03T02:00:00Z" });
  assert.equal(policy.codexReview([older, newer], sha).state, "pending");
});

test("a newer CI failure supersedes an older successful run", () => {
  const path = policy.CHECK_WORKFLOWS[0][1];
  assert.equal(policy.workflowState([run(path), run(path, { id: 11, conclusion: "failure" })], path, sha).state, "failed");
  assert.equal(policy.workflowState([run(path, { head_sha: oldSha })], path, sha).state, "missing");
});

test("only complete current evidence reaches human-review readiness", () => {
  const value = { pr: pr(), errors: [], codex: policy.codexReview([codexComment()], sha),
    claude: { state: "completed" }, checks: [{ state: "completed" }], scope: { content: true } };
  assert.equal(policy.readiness(value), "ready-for-human-review");
  assert.equal(policy.readiness({ ...value, claude: { state: "missing" } }), "waiting");
  assert.equal(policy.readiness({ ...value, pr: pr({ draft: true }) }), "draft");
  assert.equal(policy.readiness({ ...value, errors: ["wrong issue"] }), "attention");
});

test("automation-only PRs do not wait for content review", () => {
  const value = { pr: pr(), errors: [], codex: policy.codexReview([codexComment()], sha),
    claude: { state: "not-required" }, checks: [], scope: { content: false } };
  assert.equal(policy.readiness(value), "ready-for-human-review");
  value.codex.security = { state: "findings" };
  assert.equal(policy.readiness(value), "attention");
});

test("successful workflow with a skipped Claude job is not review evidence", async () => {
  const { github } = fake({ jobs: { 10: [{ name: "Claude content review", conclusion: "skipped" }] } });
  assert.equal((await api.claudeReview(github, repo, pr(), [run()])).state, "missing");
});

test("completed review is reusable after a later deduplicated workflow", async () => {
  const { github } = fake({ jobs: { 10: [reviewedJob()], 11: [{ name: "Claude content review", conclusion: "skipped" }] } });
  assert.equal((await api.claudeReview(github, repo, pr(), [run(), run(undefined, { id: 11 })])).state, "completed");
});

test("review from another PR or from a prior head is not reused", async () => {
  const { github } = fake({ jobs: { 10: [reviewedJob()] } });
  assert.equal((await api.claudeReview(github, repo, pr(), [run(undefined, { pull_requests: [{ number: 99 }] })])).state, "missing");
  assert.equal((await api.claudeReview(github, repo, pr(), [run(undefined, { head_sha: oldSha })])).state, "missing");
});

test("draft routing never starts an AI review or enumerates prior runs", async () => {
  const { github, calls } = fake({ pr: pr({ draft: true }) });
  const core = coreStub();
  await api.classify(github, context(), core);
  assert.equal(core.outputs.review, "false");
  assert.ok(!calls.some(([endpoint]) => endpoint === "runs"));
});

test("completed current-commit content review avoids another Claude invocation", async () => {
  const { github } = fake({ runs: [run()], jobs: { 10: [reviewedJob()] } });
  const core = coreStub();
  await api.classify(github, context(), core);
  assert.equal(core.outputs.review, "false");
  assert.equal(core.outputs.head_sha, sha);
});

test("code-only routing avoids content review but mixed changes request it", async () => {
  const code = fake({ files: [{ filename: ".github/scripts/shared-note.cjs" }] });
  const core = coreStub(); await api.classify(code.github, context(), core);
  assert.equal(core.outputs.review, "false");
  const mixed = fake({ files: [{ filename: "docs/kor/NOTE.md" }, { filename: "scripts/shared-note.py" }] });
  const mixedCore = coreStub(); await api.classify(mixed.github, context(), mixedCore);
  assert.equal(mixedCore.outputs.review, "true");
});

test("file routing uses pagination and includes a document after the first 100 files", async () => {
  const files = Array.from({ length: 100 }, (_, index) => ({ filename: `scripts/shared-${index}.py` }));
  files.push({ filename: "docs/kor/NOTE.md" });
  const { github, calls } = fake({ files });
  const core = coreStub(); await api.classify(github, context(), core);
  assert.equal(core.outputs.review, "true");
  assert.equal(calls.find(([endpoint]) => endpoint === "files")[1].per_page, 100);
});

test("an incomplete API file list cannot silently skip content review", async () => {
  const { github } = fake({ pr: pr({ changed_files: 102 }), files: [{ filename: "scripts/shared-note.py" }] });
  await assert.rejects(api.classify(github, context(), coreStub()), /incomplete changed-file list/);
});

test("an older workflow event cannot review a newer PR head", async () => {
  const current = pr(); current.head.sha = oldSha;
  const { github, calls } = fake({ pr: current });
  const core = coreStub(); await api.classify(github, context(), core);
  assert.equal(core.outputs.review, "false");
  assert.ok(!calls.some(([endpoint]) => endpoint === "files"));
});

test("a head change during audit invalidates the report snapshot", async () => {
  const newer = pr(); newer.head.sha = oldSha;
  const { github } = fake({ prSequence: [pr(), newer] });
  assert.equal((await api.inspect(github, repo, 171)).state, "superseded");
});

test("the complete read-only audit combines current reviews and all configured checks", async () => {
  const runs = [run(), ...policy.CHECK_WORKFLOWS.map(([, path], index) => run(path, { id: 20 + index }))];
  const { github } = fake({ runs, comments: [codexComment()], jobs: { 10: [reviewedJob()] } });
  const report = await api.inspect(github, repo, 171);
  assert.equal(report.state, "ready-for-human-review");
  assert.equal(report.checks.length, 3);
  assert.equal(report.codex.security.state, "missing");
  assert.match(policy.renderReport(report), new RegExp(sha));
});

test("a green action without verified execution cannot satisfy content review", async () => {
  const unverified = { name: "Claude content review", conclusion: "success" };
  const failedVerification = reviewedJob(); failedVerification.steps[0].conclusion = "failure";
  for (const job of [unverified, failedVerification]) {
    const { github } = fake({ jobs: { 10: [job] } });
    assert.equal((await api.claudeReview(github, repo, pr(), [run()])).state, "missing");
  }
});

test("a workflow differing from the default branch waits without claiming a review", async () => {
  const { github } = fake({ workflowMismatch: true });
  const core = coreStub(); await api.classify(github, context(), core);
  assert.equal(core.outputs.review, "false");
});

test("missing workflow waits but authentication errors fail routing", async () => {
  const absent = fake({ workflowError: { status: 404 } });
  const core = coreStub(); await api.classify(absent.github, context(), core);
  assert.equal(core.outputs.review, "false");
  const denied = fake({ workflowError: { status: 403 } });
  await assert.rejects(api.classify(denied.github, context(), coreStub()));
});

test("404 mirror becomes a policy error but authentication failure remains an error", async () => {
  const missing = fake({ issueError: { status: 404 } });
  assert.ok((await api.pullContext(missing.github, repo, 171)).errors.length);
  const denied = fake({ issueError: { status: 403 } });
  await assert.rejects(api.pullContext(denied.github, repo, 171));
});

test("workflow-run events fall back to an open PR for the exact head", async () => {
  const { github } = fake({ prs: [pr(), pr({ number: 172, head: { sha: oldSha } })] });
  const value = context({ eventName: "workflow_run", payload: { workflow_run: { head_repository: { full_name: repository }, head_branch: "feat/cod-484-update", head_sha: sha, pull_requests: [] } } });
  assert.deepEqual(await audit.targetPrs(github, value), [171]);
  value.payload.workflow_run.head_repository.full_name = "someone/fork";
  assert.deepEqual(await audit.targetPrs(github, value), []);
});

test("manual audit accepts only a numeric PR ID", async () => {
  const { github } = fake();
  await assert.rejects(audit.targetPrs(github, context({ eventName: "workflow_dispatch", payload: { inputs: { pr_number: "171; anything" } } })));
  assert.deepEqual(await audit.targetPrs(github, context({ eventName: "workflow_dispatch", payload: { inputs: { pr_number: "171" } } })), [171]);
});

test("audit resolver excludes closed, foreign and stale linked PRs", async () => {
  const value = context({ eventName: "workflow_run", payload: { workflow_run: {
    head_repository: { full_name: repository }, head_sha: sha,
    pull_requests: [{ number: 171 }, { number: 171 }],
  } } });
  for (const current of [pr({ state: "closed" }), pr({ head: { sha: oldSha, repo: { full_name: repository } } }),
    pr({ head: { sha, repo: { full_name: "someone/fork" } } })]) {
    assert.deepEqual(await audit.targetPrs(fake({ pr: current }).github, value), []);
  }
  const ready = fake();
  assert.deepEqual(await audit.targetPrs(ready.github, value), [171]);
  assert.equal(ready.calls.filter(([name]) => name === "pulls.get").length, 1);
});

test("audit resolver skips vanished PRs but fails authentication errors", async () => {
  assert.deepEqual(await audit.targetPrs(fake({ prError: { status: 404 } }).github, context()), []);
  await assert.rejects(audit.targetPrs(fake({ prError: { status: 403 } }).github, context()));
  assert.deepEqual(await audit.targetPrs(fake({ pr: pr({ state: "closed" }) }).github, context()), []);
});

test("audit resolver exports an empty matrix for events without open PRs", async () => {
  const core = coreStub();
  await audit.resolve({ github: fake({ pr: pr({ state: "closed" }) }).github, context: context(), core });
  assert.equal(core.outputs.prs, "[]");
  assert.equal(core.writes, 1);
  const ready = coreStub();
  await audit.resolve({ github: fake().github, context: context(), core: ready });
  assert.equal(ready.outputs.prs, "[171]");
});

test("matrix audit inspects only its resolved PR and validates the number", async () => {
  const core = coreStub();
  const value = context({ eventName: "workflow_run", payload: {} });
  await audit.run({ github: fake().github, context: value, core, number: 171 });
  assert.match(core.chunks.join(""), /PR #171/);
  await assert.rejects(audit.run({ github: fake().github, context: value, core, number: "171" }));
});

test("report escapes PR-controlled Markdown and never calls mutation APIs", async () => {
  const value = pr(); value.head.ref = "feat/bad|<script>";
  const { github } = fake({ pr: value });
  const core = coreStub();
  await audit.run({ github, context: context(), core });
  assert.equal(core.writes, 1);
  const summary = core.chunks.join("");
  assert.match(summary, /&lt;script&gt;/);
  assert.match(summary, /not merge approval/);
  assert.ok(!summary.includes("<script>"));
});
