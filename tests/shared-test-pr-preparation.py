"""Offline auth, retry and side-effect-boundary regression tests."""

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / ".github/scripts" / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prepare = load("test_prepare", "shared-prepare-pr.py")
linear = load("test_linear_retry", "ensure_linear_issue.py")
api = prepare.api
URL = "https://api.github.com/repos/owner/repo"


def response(value):
    return contextlib.closing(io.BytesIO(json.dumps(value).encode()))


def failure(status, headers=None):
    return urllib.error.HTTPError(
        URL, status, "hidden-fixture", headers or {}, io.BytesIO(b"private-body-fixture")
    )


class TransportTests(unittest.TestCase):
    def request(self, **kwargs):
        return api.request_json(
            "GitHub", URL, "synthetic-credential", credential="GH_PAT", **kwargs
        )

    def test_auth_and_access_failures_are_not_retried_or_disclosed(self):
        for status in (401, 403):
            with self.subTest(status=status), patch.object(
                api.urllib.request, "urlopen", side_effect=failure(status)
            ) as call:
                with self.assertRaises(api.ApiFailure) as raised:
                    self.request(read_only=True)
                message = str(raised.exception)
                self.assertIn(str(status), message)
                self.assertIn("GH_PAT", message)
                self.assertNotIn("private-body-fixture", message)
                self.assertNotIn("synthetic-credential", message)
                self.assertEqual(call.call_count, 1)

    def test_transient_reads_retry_and_honor_a_bounded_retry_after(self):
        for status in (429, 502, 503):
            with self.subTest(status=status), patch.object(
                api.urllib.request,
                "urlopen",
                side_effect=[failure(status, {"Retry-After": "999"}), response({"ok": True})],
            ) as call, patch.object(api.time, "sleep") as sleep:
                self.assertEqual(self.request(read_only=True), {"ok": True})
                self.assertEqual(call.call_count, 2)
                sleep.assert_called_once_with(10.0)

    def test_read_retries_stop_after_three_attempts(self):
        def unavailable(*args, **kwargs):
            raise failure(503)

        with patch.object(
            api.urllib.request, "urlopen", side_effect=unavailable
        ) as call, patch.object(api.time, "sleep"):
            with self.assertRaises(api.ApiFailure):
                self.request(read_only=True)
            self.assertEqual(call.call_count, 3)

    def test_mutation_errors_never_repeat_the_request(self):
        for error in (
            failure(503),
            failure(429),
            urllib.error.URLError("private-network-fixture"),
            TimeoutError(),
        ):
            with self.subTest(error=type(error)), patch.object(
                api.urllib.request, "urlopen", side_effect=error
            ) as call:
                with self.assertRaises(api.ApiFailure) as raised:
                    self.request(payload={"mutation": "create"})
                self.assertIn("outcome may be unknown", str(raised.exception))
                self.assertNotIn("private-", str(raised.exception))
                self.assertEqual(call.call_count, 1)

    def test_network_read_retries_can_recover(self):
        with patch.object(
            api.urllib.request, "urlopen", side_effect=[TimeoutError(), response([])]
        ), patch.object(api.time, "sleep"):
            self.assertEqual(self.request(read_only=True), [])

    def test_invalid_json_is_not_printed_or_retried(self):
        with patch.object(
            api.urllib.request,
            "urlopen",
            return_value=contextlib.closing(io.BytesIO(b"private-body-fixture")),
        ) as call:
            with self.assertRaises(api.ApiFailure) as raised:
                self.request()
            self.assertNotIn("private-body", str(raised.exception))
            self.assertEqual(call.call_count, 1)

    def test_missing_credential_makes_no_request(self):
        with patch.object(api.urllib.request, "urlopen") as call:
            with self.assertRaises(api.ApiFailure):
                api.request_json("GitHub", URL, "", credential="GH_PAT")
            call.assert_not_called()


class PreflightTests(unittest.TestCase):
    def test_app_is_preferred_and_partial_app_config_cannot_fall_back(self):
        self.assertEqual(prepare.auth_mode({"GH_PAT": "synthetic"}), "pat")
        self.assertEqual(
            prepare.auth_mode(
                {
                    "AUTOMATION_APP_CLIENT_ID": "id",
                    "AUTOMATION_APP_PRIVATE_KEY": "key",
                    "GH_PAT": "synthetic",
                }
            ),
            "app",
        )
        for env in (
            {},
            {"AUTOMATION_APP_CLIENT_ID": "id", "GH_PAT": "synthetic"},
            {"AUTOMATION_APP_PRIVATE_KEY": "key", "GH_PAT": "synthetic"},
        ):
            with self.assertRaises(api.ApiFailure):
                prepare.auth_mode(env)

    def test_invalid_repository_cannot_redirect_a_credential(self):
        with patch.dict(
            os.environ, {"GITHUB_REPOSITORY": "owner/repo/../../elsewhere"}
        ), patch.object(api, "request_json") as call:
            with self.assertRaises(api.ApiFailure):
                prepare.github("", credential="fixture")
            call.assert_not_called()

    def test_preflight_completes_reads_before_the_validated_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "output"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GITHUB_OUTPUT": str(output),
                "AUTH_MODE": "app",
                "GH_TOKEN": "app-fixture",
                "LINEAR_API_KEY": "linear-fixture",
            }
            responses = [
                {"full_name": "owner/repo"},
                [],
                [],
                {"data": {"viewer": {"id": "viewer"}}},
            ]
            with patch.dict(os.environ, env, clear=True), patch.object(
                api, "request_json", side_effect=responses
            ) as call:
                prepare.preflight()
            self.assertEqual(call.call_count, 4)
            self.assertEqual(
                [item.args[1] for item in call.call_args_list[:3]],
                [URL, URL + "/issues?per_page=1", URL + "/pulls?per_page=1"],
            )
            self.assertTrue(all(item.kwargs["read_only"] for item in call.call_args_list))
            self.assertEqual(output.read_text(), "validated=true\n")

    def test_malformed_github_read_cannot_produce_success_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "output"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GITHUB_OUTPUT": str(output),
                "AUTH_MODE": "pat",
                "GH_TOKEN": "pat-fixture",
            }
            responses = [{"full_name": "owner/repo"}, {"message": "private-body-fixture"}]
            with patch.dict(os.environ, env, clear=True), patch.object(
                api, "request_json", side_effect=responses
            ) as call:
                with self.assertRaises(api.ApiFailure) as raised:
                    prepare.preflight()
            self.assertEqual(call.call_count, 2)
            self.assertFalse(output.exists())
            self.assertNotIn("private-body-fixture", str(raised.exception))

    def test_linear_graphql_rejection_produces_no_success_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "output"
            env = {
                "GITHUB_REPOSITORY": "owner/repo",
                "GITHUB_OUTPUT": str(output),
                "AUTH_MODE": "pat",
                "GH_TOKEN": "pat-fixture",
                "LINEAR_API_KEY": "linear-fixture",
            }
            responses = [
                {"full_name": "owner/repo"},
                [],
                [],
                {"errors": [{"message": "private-graphql-fixture"}]},
            ]
            with patch.dict(os.environ, env, clear=True), patch.object(
                api, "request_json", side_effect=responses
            ):
                with self.assertRaises(api.ApiFailure) as raised:
                    prepare.preflight()
            self.assertNotIn("private-graphql-fixture", str(raised.exception))
            self.assertFalse(output.exists())

    def test_linear_queries_are_retryable_but_mutations_are_not(self):
        with patch.object(linear.api, "request_json", return_value={"data": {}}) as call:
            linear.graphql("query($id: String!) { issue(id: $id) { id } }")
            self.assertTrue(call.call_args.kwargs["read_only"])
            linear.graphql("mutation { issueCreate(input: {}) { success } }")
            self.assertFalse(call.call_args.kwargs["read_only"])

    def test_deleted_week_original_is_rejected_before_reopening(self):
        issue = {
            "identifier": "COD-123",
            "archivedAt": "2026-12-01",
            "team": {"id": "team"},
            "project": {"id": "project"},
            "state": {"type": "completed"},
        }
        with self.assertRaisesRegex(SystemExit, "restore the original"):
            linear.validate_issue(issue, "team", "project", allow_completed=True)


class WorkflowTests(unittest.TestCase):
    def test_existing_pr_lookup_needs_no_pat_app_or_linear_credential(self):
        workflow = (ROOT / ".github/workflows/prepare-feature-pr.yml").read_text(encoding="utf-8")
        lookup = workflow.split("- name: Check for an existing PR\n", 1)[1].split(
            "\n      - name:", 1
        )[0]
        self.assertIn("github-token: ${{ github.token }}", lookup)
        self.assertNotIn("secrets.", lookup)
        selection = workflow.split("- name: Select automation authentication\n", 1)[1].split(
            "\n      - name:", 1
        )[0]
        self.assertIn(
            "steps.existing_pr.outputs.found == 'false' || inputs.validate_only == true", selection
        )

    def test_mutations_are_gated_by_preflight_and_validation_only(self):
        workflow = (ROOT / ".github/workflows/prepare-feature-pr.yml").read_text(encoding="utf-8")
        for name in ("Ensure Linear issue", "Ensure mirrored GitHub issue", "Create draft PR"):
            block = workflow.split(f"- name: {name}\n", 1)[1].split("\n      - name:", 1)[0]
            self.assertIn("steps.preflight.outputs.validated == 'true'", block)
            self.assertIn("inputs.validate_only != true", block)
            self.assertNotIn("retries:", block)  # Never blindly retry creation.
        self.assertIn("if: always()", workflow.split("- name: Write automation summary", 1)[1])
        app = workflow.split("- name: Create repository-scoped GitHub App token", 1)[1].split(
            "\n      - name:", 1
        )[0]
        self.assertIn("repositories: ${{ github.event.repository.name }}", app)
        self.assertNotIn("permission-contents: write", app)
        self.assertNotIn("skip-token-revoke:", app)


if __name__ == "__main__":
    unittest.main(verbosity=2)
