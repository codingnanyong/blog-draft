"""Regression tests use temporary repositories and synthetic secret values.

Run: python -B tests/shared-test-repository.py
No credentials, network requests, or writes to the real repository's index.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


guards = load("test_guards", ".agents/hooks/shared-guards.py")
git_hook = load("test_git_hook", ".agents/hooks/shared-git-hook.py")
codex = load("test_codex_guard", ".agents/hooks/codex-guard.py")
checks = load("test_checks", ".github/scripts/shared-check-repository.py")
linear_helper = load("test_linear_helper", ".github/scripts/ensure_linear_issue.py")
claude_check = load("test_claude_check", ".github/scripts/shared-check-claude-review.py")


class ClaudeExecutionTests(unittest.TestCase):
    def test_skipped_action_has_no_execution_evidence(self):
        with self.assertRaises(ValueError):
            claude_check.validate_execution("", tempfile.gettempdir())

    def test_only_an_actual_success_result_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "execution.json"
            path.write_text(json.dumps([{"type": "result", "subtype": "success", "is_error": False}]), encoding="utf-8")
            claude_check.validate_execution(str(path), folder)
            for turns in ([], {}, [{"type": "system"}], [{"type": "result", "subtype": "success", "is_error": True}]):
                path.write_text(json.dumps(turns), encoding="utf-8")
                with self.assertRaises(ValueError):
                    claude_check.validate_execution(str(path), folder)

    def test_invalid_output_is_not_disclosed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "execution.json"
            path.write_text("sensitive-response-fixture", encoding="utf-8")
            with self.assertRaises(ValueError) as raised:
                claude_check.validate_execution(str(path), folder)
            self.assertNotIn("sensitive-response-fixture", str(raised.exception))

    def test_evidence_cannot_be_read_outside_runner_temp(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                claude_check.validate_execution(__file__, folder)


class GuardTests(unittest.TestCase):
    def test_secret_reports_never_include_value(self):
        token = "ghp_" + "A" * 36
        result = guards.check_file_change("config.json", '{"token":"' + token + '"}', "", overwrites_existing=False)
        self.assertEqual(result[0], "deny")
        self.assertNotIn(token, result[1])

    def test_known_secret_formats(self):
        samples = (
            "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
            "https://hooks.slack.com/" + "services/T123/B456/" + "a" * 24,
            "AKIA" + "A" * 16,
            "AIza" + "b" * 35,
            "github_pat_" + "a" * 70,
        )
        for sample in samples:
            with self.subTest(kind=sample[:4]):
                self.assertTrue(guards.secrets.find_secrets(sample))

    def test_placeholders_are_allowed(self):
        self.assertEqual(guards.secrets.find_secrets("GH_PAT=replace-me\nLINEAR_API_KEY=<local-value>"), [])

    def test_env_paths_and_example(self):
        for name in (".env", "nested/.env.local", "nested\\.env.production", "nested/.ENV.LOCAL"):
            with self.subTest(path=name):
                self.assertEqual(guards.check_file_change(name, "", "", overwrites_existing=False)[0], "deny")
        self.assertIsNone(guards.check_file_change(".env.example", "KEY=replace-me", "", overwrites_existing=False))

    def test_protected_push_and_force_are_denied(self):
        for command in ("git push origin HEAD:main", "git push origin HEAD:develop", "git push --force origin feat/test"):
            with self.subTest(command=command):
                self.assertEqual(guards.check_command(command, str(ROOT))[0], "deny")

    def test_read_only_git_is_allowed(self):
        self.assertIsNone(guards.check_command("git status --short", str(ROOT)))

    def test_later_denial_wins_over_earlier_approval(self):
        command = "git push origin feat/test; git push --force origin feat/test"
        self.assertEqual(guards.check_command(command, str(ROOT))[0], "deny")

    def test_per_command_hook_override_is_denied(self):
        self.assertEqual(guards.check_command("git -c core.hooksPath=/tmp commit -m example", str(ROOT))[0], "deny")

    def test_image_replacement_is_blocked(self):
        result = guards.check_file_change("posts/2026/12/#015_probe/images/01.png", "", "", overwrites_existing=True)
        self.assertEqual(result[0], "deny")


class CodexTests(unittest.TestCase):
    def evaluate(self, tool, command):
        return codex.evaluate({"tool_name": tool, "cwd": str(ROOT), "tool_input": {"command": command}})

    def test_bash_denial_uses_supported_protocol(self):
        result = self.evaluate("Bash", "git push --force origin feat/test")
        self.assertEqual(result["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_approval_reminder_does_not_emit_unsupported_ask(self):
        result = self.evaluate("Bash", "git push origin feat/test")
        self.assertIn("additionalContext", result["hookSpecificOutput"])
        self.assertNotIn("permissionDecision", result["hookSpecificOutput"])

    def test_patch_env_and_image_checks(self):
        for command in (
            "*** Begin Patch\n*** Add File: .env.local\n+KEY=replace-me\n*** End Patch",
            "*** Begin Patch\n*** Update File: posts/2026/12/#015_probe/images/01.png\n-old\n+new\n*** End Patch",
        ):
            with self.subTest(patch=command.splitlines()[1]):
                result = self.evaluate("apply_patch", command)
                self.assertEqual(result["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_normal_patch_is_allowed(self):
        self.assertEqual(self.evaluate("apply_patch", "*** Begin Patch\n*** Add File: docs/shared-note.md\n+Hello\n*** End Patch"), {})

    def test_later_patch_denial_wins_over_approval_reminder(self):
        command = "*** Begin Patch\n*** Update File: posts/2026/12/#015_probe/index.ko.md\n-status: draft\n+status: published\n*** Add File: .env.local\n+KEY=replace-me\n*** End Patch"
        result = self.evaluate("apply_patch", command)
        self.assertEqual(result["hookSpecificOutput"]["permissionDecision"], "deny")


class ContentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.paths = []

    def write(self, relative, data):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        self.paths.append(relative)

    def post(self, language="ko", status="draft", body="", description="Description"):
        self.write(f"posts/2026/12/#015_probe/index.{language}.md", (
            f'---\ntitle: "Probe"\ndescription: "{description}"\ntags: [css]\n'
            f'date: 2026-12-07\nstatus: {status}\n---\n# Probe\n{body}\n'
        ))

    def test_valid_bilingual_posts(self):
        self.post(); self.post("en")
        self.assertEqual(checks.check_paths(self.root, self.paths), [])

    def test_missing_language_pair_and_image(self):
        self.post(body="![diagram](./images/missing.png)")
        result = "\n".join(checks.check_paths(self.root, self.paths))
        self.assertIn("missing language pair", result)
        self.assertIn("missing or out-of-repository image", result)

    def test_status_mismatch(self):
        self.post(); self.post("en", status="published")
        self.assertIn("date/status differ", "\n".join(checks.check_paths(self.root, self.paths)))

    def test_multibyte_description_limit(self):
        self.post(description="가" * 47); self.post("en")
        self.assertIn("140 UTF-8 bytes", "\n".join(checks.check_paths(self.root, self.paths)))

    def test_corrupt_png(self):
        self.write("posts/image.png", b"not a png")
        self.assertIn("invalid PNG signature", "\n".join(checks.check_paths(self.root, self.paths)))

    def test_secret_in_non_markdown_file_is_detected_without_disclosure(self):
        token = "ghp_" + "z" * 36
        self.write("config.json", json.dumps({"token": token}))
        result = "\n".join(checks.check_paths(self.root, self.paths))
        self.assertIn("possible GitHub token", result)
        self.assertNotIn(token, result)

    def test_duplicate_frontmatter_is_rejected(self):
        with self.assertRaises(ValueError):
            checks.frontmatter("---\nstatus: draft\nstatus: published\n---\n")

    def test_wrong_post_folder_is_rejected(self):
        self.write("posts/wrong/index.ko.md", "# Probe")
        self.assertIn("use posts/YYYY/MM", "\n".join(checks.check_paths(self.root, self.paths)))

    def test_outside_image_is_rejected_even_if_file_exists(self):
        self.post(body="![outside](../../../../../../outside.png)"); self.post("en")
        self.assertIn("out-of-repository", "\n".join(checks.check_paths(self.root, self.paths)))


@contextlib.contextmanager
def working_directory(path):
    previous = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(previous)


class GitIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "--quiet")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "user.name", "Guard fixture")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_initial_commit_and_unicode_filename(self):
        self.write("posts/한 글.md", "NO.001\n")
        self.git("add", "--", "posts/한 글.md")
        with working_directory(self.root):
            self.assertEqual(git_hook.pre_commit(), [])

    def test_staged_secret_remains_blocked_after_unstaged_cleanup(self):
        self.write("config.json", '{"token":"' + "ghp_" + "B" * 36 + '"}')
        self.git("add", "--", "config.json")
        self.write("config.json", '{"token":"replace-me"}')
        with working_directory(self.root):
            self.assertIn("GitHub token", "\n".join(git_hook.pre_commit()))

    def test_unicode_image_overwrite_is_blocked(self):
        name = "posts/2026/12/#015_probe/images/한 그림.png"
        self.write(name, "old image")
        self.git("add", "--", name)
        self.git("commit", "--quiet", "-m", "fixture image")
        self.write(name, "replacement image")
        self.git("add", "--", name)
        with working_directory(self.root):
            self.assertIn("Never overwrite", "\n".join(git_hook.pre_commit()))

    def test_failed_git_inspection_does_not_succeed(self):
        with tempfile.TemporaryDirectory() as outside, working_directory(outside):
            result = subprocess.run([sys.executable, str(ROOT / ".agents/hooks/shared-git-hook.py"), "pre-commit"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("inspection failed", result.stderr)

    def test_pre_push_blocks_protected_destination_without_pushing(self):
        payload = f"refs/heads/feat/test {'1' * 40} refs/heads/main {'0' * 40}\n"
        with patch.object(sys, "stdin", io.StringIO(payload)):
            self.assertIn("main", "\n".join(git_hook.pre_push()))

    def test_image_type_change_is_an_overwrite(self):
        relative = "posts/2026/12/#015_probe/images/01.png"
        completed = subprocess.CompletedProcess([], 0, stdout=b"replacement")
        with patch.object(git_hook, "git", return_value=f"T\0{relative}\0"), patch.object(git_hook.subprocess, "run", return_value=completed):
            self.assertIn("Never overwrite", "\n".join(git_hook.pre_commit()))


def find_shell():
    shell = shutil.which("sh")
    if not shell and os.name == "nt" and shutil.which("git"):
        candidate = Path(shutil.which("git")).resolve().parent.parent / "bin/sh.exe"
        if candidate.is_file():
            shell = str(candidate)
    return shell


class LauncherTests(unittest.TestCase):
    @unittest.skipUnless(find_shell(), "POSIX shell required for launcher test")
    def test_missing_python_fails_closed(self):
        # Keep only dirname available: the runner cannot discover an interpreter.
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            dirname = directory / "dirname"
            dirname.write_text('#!/bin/sh\nprintf "%s\\n" "${1%/*}"\n', encoding="utf-8", newline="\n")
            dirname.chmod(0o755)
            result = subprocess.run(
                [find_shell(), (ROOT / ".agents/hooks/shared-run.sh").as_posix(), "shared-git-hook", "pre-commit"],
                env={**os.environ, "PATH": str(directory)}, capture_output=True, text=True,
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("NOT checked", result.stderr)


class ApiErrorTests(unittest.TestCase):
    def test_http_error_does_not_disclose_response(self):
        marker = "sensitive-response-fixture"
        error = urllib.error.HTTPError("https://api.linear.app/graphql", 401, "unauthorized", {}, io.BytesIO(marker.encode()))
        with patch.dict(os.environ, {"LINEAR_API_KEY": "replace-me"}), patch.object(linear_helper.api.urllib.request, "urlopen", side_effect=error):
            with self.assertRaises(SystemExit) as raised:
                linear_helper.graphql("query { viewer { id } }")
        self.assertIn("401", str(raised.exception))
        self.assertNotIn(marker, str(raised.exception))

    def test_graphql_error_does_not_disclose_response(self):
        with self.assertRaises(SystemExit) as raised:
            linear_helper.data_or_die({"errors": [{"message": "sensitive-response-fixture"}]})
        self.assertNotIn("sensitive-response-fixture", str(raised.exception))


if __name__ == "__main__":
    unittest.main(verbosity=2)
