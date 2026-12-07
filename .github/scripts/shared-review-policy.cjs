"use strict";

// Pure review routing and state checks. No API calls or repository mutations.
const CODEX_BOT = "chatgpt-codex-connector[bot]";
const CLAUDE_WORKFLOW = ".github/workflows/claude-review.yml";
const CHECK_WORKFLOWS = [
  ["PR policy", ".github/workflows/pr-policy.yml"],
  ["PR metadata", ".github/workflows/pr-metadata.yml"],
  ["Repository checks", ".github/workflows/shared-repository-checks.yml"],
];

function classifyFiles(files) {
  const paths = files.flatMap(file => typeof file === "string"
    ? [file] : [file.filename, file.previous_filename].filter(Boolean));
  const content = paths.some(path => /^(posts\/|templates\/|references\/|docs\/|README(?:\.[a-z]{2})?\.md$|CONTRIBUTING\.md$|CODE_OF_CONDUCT\.md$|SECURITY\.md$)/i.test(path));
  const automation = paths.some(path => /^(\.(github|agents|claude|codex)\/|tests\/|scripts\/|AGENTS\.md$|CLAUDE\.md$|\.env\.example$|\.gitattributes$|\.gitignore$)/i.test(path)
    || /\.(py|[cm]?js|sh|ya?ml|toml|jsonc?)$/i.test(path));
  return { content, automation, scope: content ? (automation ? "mixed" : "content") : (automation ? "automation" : "other") };
}

function issueReferences(pr) {
  return {
    titleId: pr.title.match(/^(COD-\d+)\b/i)?.[1]?.toUpperCase(),
    linearId: (pr.body || "").match(/\bCloses\s+(COD-\d+)\b/i)?.[1]?.toUpperCase(),
    issueNumber: Number((pr.body || "").match(/\bCloses\s+#(\d+)\b/i)?.[1]) || null,
    branchId: pr.head.ref.match(/^feat\/cod-(\d+)-/)?.[1],
  };
}

function validateLinks(pr, issue, repository) {
  const errors = [];
  if (pr.head.repo?.full_name !== repository) errors.push("PR branch must belong to this repository");
  if (pr.base.ref === "main") {
    if (pr.head.ref !== "develop") errors.push("main accepts PRs only from develop");
    return errors;
  }
  if (pr.base.ref !== "develop") errors.push("Unsupported PR base; use develop");
  if (!/^feat\/[a-z0-9][a-z0-9-]*$/.test(pr.head.ref)) errors.push("develop accepts only feat/<slug>");
  const refs = issueReferences(pr);
  if (!refs.titleId || !refs.linearId || !refs.issueNumber) {
    errors.push("Missing issue pair: COD-n title, Closes COD-n, and Closes #n");
  }
  if (refs.titleId && refs.linearId && refs.titleId !== refs.linearId) errors.push("Title and body reference different Linear issues");
  if (refs.branchId && refs.linearId && `COD-${refs.branchId}` !== refs.linearId) errors.push("Weekly branch and PR reference different Linear issues");
  if (refs.issueNumber) {
    if (!issue || issue.pull_request || issue.number !== refs.issueNumber || issue.title.match(/^(COD-\d+)\b/i)?.[1]?.toUpperCase() !== refs.linearId) {
      errors.push("GitHub issue is not the matching Linear mirror");
    } else if (issue.state !== "open") {
      errors.push("Mirror issue must be open before merging");
    }
  }
  return errors;
}

function reviewState(record, sha) {
  if (!record?.status) return { state: "missing", detail: "No review record" };
  if (record.commit_sha !== sha) return { state: "stale", detail: "Review targets an older commit" };
  if (["failed", "error", "cancelled", "canceled"].includes(record.status)) return { state: "failed", detail: record.status };
  if (record.status !== "completed") return { state: "pending", detail: record.status };
  if (typeof record.has_any_findings !== "boolean" || typeof record.has_unresolved_findings !== "boolean") {
    return { state: "unknown", detail: "Incomplete review result; inspect the PR" };
  }
  return record.has_unresolved_findings
    ? { state: "findings", detail: "Unresolved review findings" }
    : { state: "completed", detail: record.has_any_findings ? "Findings marked resolved; verify their resolution" : "Completed without findings" };
}

function codexReview(comments, sha) {
  const records = comments.filter(comment => comment.user?.login === CODEX_BOT && comment.user?.type === "Bot")
    .slice().sort((a, b) => String(b.updated_at).localeCompare(String(a.updated_at)));
  for (const comment of records) {
    const match = (comment.body || "").match(/<!-- codex-review-state:v1\s+([\s\S]*?)\s*-->/);
    if (!match) continue;
    try {
      const record = JSON.parse(match[1]);
      return { ...reviewState(record.code_review, sha), security: reviewState(record.security_review, sha) };
    } catch {
      return { state: "unknown", detail: "Invalid Codex summary metadata", security: { state: "unknown", detail: "Unverified" } };
    }
  }
  return { state: "missing", detail: "No verifiable Codex summary", security: { state: "missing", detail: "Not recorded" } };
}

function workflowPath(run) { return (run.path || "").split("@")[0]; }
function newestRuns(runs) { return runs.slice().sort((a, b) => Number(b.id) - Number(a.id)); }

function workflowState(runs, path, sha) {
  const run = newestRuns(runs).find(item => item.head_sha === sha && workflowPath(item) === path);
  if (!run) return { state: "missing", detail: "Not run on current commit" };
  if (run.status !== "completed") return { state: "pending", detail: run.status };
  return { state: run.conclusion === "success" ? "completed" : "failed", detail: run.conclusion || "No conclusion" };
}

function readiness({ pr, errors, codex, claude, checks, scope }) {
  if (errors.length) return "attention";
  if (pr.draft) return "draft";
  const required = [codex, ...checks, ...(scope.content ? [claude] : [])];
  if ([...required, codex.security].some(item => ["failed", "findings"].includes(item?.state))) return "attention";
  return required.every(item => item.state === "completed") ? "ready-for-human-review" : "waiting";
}

function cell(value) {
  return String(value ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/\|/g, "\\|").replace(/`/g, "&#96;").replace(/[\r\n]+/g, " ");
}

function renderReport(report) {
  const { pr, scope, errors, codex, claude, checks, state } = report;
  const rows = [
    ["Issue / branch links", errors.length ? "attention" : "completed", errors.join("; ") || "References match"],
    ["Claude content review", scope.content ? claude.state : "not-required", scope.content ? claude.detail : "No content changes"],
    ["Codex code review", codex.state, codex.detail],
    ["Codex security review (optional)", codex.security.state, codex.security.detail],
    ...checks.map(item => [item.name, item.state, item.detail]),
  ];
  return [
    `## PR #${pr.number}: ${cell(state)}`,
    `Commit: **${cell(pr.head.sha)}** · Scope: **${cell(scope.scope)}**`,
    `Branch: ${cell(pr.head.ref)} → ${cell(pr.base.ref)}`,
    "", "| Check | State | Evidence |", "| --- | --- | --- |",
    ...rows.map(row => `| ${row.map(cell).join(" | ")} |`),
    "", "This is a read-only snapshot, not merge approval. Missing/stale reviews are not passes.",
    ...(state === "superseded" ? ["The PR changed during inspection; wait for a new audit of its latest commit."] : []),
    "Codex's existing automatic review remains in control; this audit never posts duplicate review requests.",
    "Publication status and live Linear/Notion state require the publish-followup procedure.", "",
  ].join("\n");
}

module.exports = { CODEX_BOT, CLAUDE_WORKFLOW, CHECK_WORKFLOWS, classifyFiles, issueReferences, validateLinks,
  codexReview, workflowPath, newestRuns, workflowState, readiness, renderReport };
