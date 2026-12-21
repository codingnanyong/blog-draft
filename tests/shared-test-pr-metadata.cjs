"use strict";

const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(__dirname, "..");
const registry = JSON.parse(fs.readFileSync(path.join(root, ".github/shared-chapters.json"), "utf8"));
const workflow = fs.readFileSync(path.join(root, ".github/workflows/pr-metadata.yml"), "utf8")
  .replace(/\r\n/g, "\n");
const script = workflow.split("          script: |\n")[1].split("\n  delete-merged-feature-branch:")[0]
  .split("\n").map(line => line.replace(/^ {12}/, "")).join("\n");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const apply = new AsyncFunction("github", "context", "core", script);

function fake(options = {}) {
  const writes = [];
  const files = options.files ?? [{ filename: "posts/2026/12/#017_functions/index.ko.md" }];
  const pr = {
    number: 192, title: "COD-575 content: functions", body: "Closes COD-575\nCloses #191",
    head: { ref: "feat/cod-575-functions", sha: "a".repeat(40) },
    base: { ref: "develop" }, labels: [{ name: "keep" }], changed_files: files.length,
    ...options.pr,
  };
  const milestones = registry.map((item, index) => ({
    number: index + 1, title: `코딩 도감 #${item.number} ${item.topic}`,
    due_on: `${item.due}T00:00:00Z`, state: index < 2 ? "closed" : "open",
  }));
  const listFiles = () => {};
  const listMilestones = () => {};
  const github = {
    rest: {
      pulls: { get: async () => ({ data: pr }), listFiles },
      repos: { getContent: async args => {
        assert.equal(args.ref, pr.head.sha);
        assert.equal(args.path, ".github/shared-chapters.json");
        if (options.registryError) throw options.registryError;
        return { data: { encoding: "base64", content: Buffer.from(JSON.stringify(options.registry ?? registry)).toString("base64") } };
      } },
      issues: { listMilestones, update: async args => writes.push(args) },
    },
    paginate: async (method, args) => {
      assert.equal(args.per_page, 100);
      if (method === listFiles) return files;
      assert.equal(method, listMilestones);
      assert.equal(args.state, "all");
      return options.milestones ?? milestones;
    },
  };
  const core = { info() {}, setFailed: message => { throw new Error(message); } };
  return { writes, run: () => apply(github, { repo: { owner: "owner", repo: "blog" },
    payload: { pull_request: { number: 192 } } }, core) };
}

test("functions selects JavaScript despite overdue open HTML/CSS; updates the mirror too", async () => {
  const fixture = fake();
  await fixture.run();
  assert.deepEqual(fixture.writes.map(write => [write.issue_number, write.milestone]), [[192, 4], [191, 4]]);
  assert.deepEqual(fixture.writes[0].labels, ["keep", "type: content", "flow: feature"]);
  assert.deepEqual(fixture.writes[0].assignees, ["owner"]);
});

test("a documentation followup inherits its registered weekly parent's topic", async () => {
  const fixture = fake({ files: [{ filename: "docs/kor/ROADMAP.md" }],
    pr: { head: { ref: "feat/cod-522-variables", sha: "b".repeat(40) } } });
  await fixture.run();
  assert.equal(fixture.writes[0].milestone, 4);
});

test("closed chapter corrections retain that topic milestone", async () => {
  const fixture = fake({ files: [{ filename: "posts/2026/10/#007_paths/index.en.md" }],
    pr: { head: { ref: "feat/cod-350-paths", sha: "a".repeat(40) } } });
  await fixture.run();
  assert.equal(fixture.writes[0].milestone, 2);
});

test("unscoped infrastructure clears an arbitrary previous chapter", async () => {
  const fixture = fake({ files: [{ filename: ".github/workflows/check.yml" }],
    pr: { head: { ref: "feat/checks", sha: "a".repeat(40) }, body: "Closes COD-1\nCloses #2" } });
  await fixture.run();
  assert.equal(fixture.writes[0].milestone, null);
});

test("an explicit topic scopes infrastructure without using deadlines", async () => {
  const fixture = fake({ files: [], pr: { head: { ref: "feat/checks", sha: "a".repeat(40) }, body: "Chapter: #04" } });
  await fixture.run();
  assert.equal(fixture.writes[0].milestone, 4);
});

test("a cross-chapter main sync has no single topic milestone", async () => {
  const fixture = fake({ files: [
    { filename: "posts/2026/12/#015_accessibility/index.ko.md" },
    { filename: "posts/2026/12/#016_variables/index.ko.md" },
  ], pr: { head: { ref: "develop", sha: "a".repeat(40) }, base: { ref: "main" } } });
  await fixture.run();
  assert.equal(fixture.writes[0].milestone, null);
});

const failures = [
  ["mismatching weekly parent", { pr: { head: { ref: "feat/cod-501-functions", sha: "a".repeat(40) } } }],
  ["contradictory explicit marker", { pr: { body: "Chapter: #03" } }],
  ["unknown explicit marker", { pr: { body: "Chapter: #99" } }],
  ["unknown weekly parent", { pr: { head: { ref: "feat/cod-999-functions", sha: "a".repeat(40) } } }],
  ["unknown specimen", { files: [{ filename: "posts/2027/01/#021_unknown/index.ko.md" }] }],
  ["rename across chapters", { files: [{ filename: "posts/2026/12/#017_functions/index.ko.md",
    previous_filename: "posts/2026/12/#015_accessibility/index.ko.md" }] }],
  ["incomplete file pagination", { pr: { changed_files: 101 } }],
  ["missing exact milestone", { milestones: [] }],
  ["wrong milestone deadline", { milestones: [{ number: 4, title: "코딩 도감 #04 JavaScript", due_on: "2027-01-04T00:00:00Z" }] }],
  ["duplicate exact milestones", { milestones: [1, 2].map(number => ({ number,
    title: "코딩 도감 #04 JavaScript", due_on: "2027-01-11T00:00:00Z" })) }],
  ["duplicate chapter", { registry: [...registry, registry[0]] }],
  ["overlapping specimen ranges", { registry: [registry[0], { ...registry[1], dex: [5, 10] }] }],
  ["duplicate weekly parent", { registry: [{ ...registry[0], weeklyIssues: [41, 41] }] }],
  ["invalid calendar date", { registry: [{ ...registry[0], due: "2026-02-30" }] }],
  ["non-Monday deadline", { registry: [{ ...registry[0], due: "2026-09-29" }] }],
  ["registry read failure", { registryError: new Error("read failed") }],
];
for (const [name, options] of failures) {
  test(`${name} fails before any metadata write`, async () => {
    const fixture = fake(options);
    await assert.rejects(fixture.run());
    assert.equal(fixture.writes.length, 0);
  });
}
