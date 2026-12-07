"""Credential selection and read-only preflight for feature PR creation."""

from __future__ import annotations

import argparse
import importlib.util
import os
from pathlib import Path
import re
import sys

spec = importlib.util.spec_from_file_location(
    "prepare_api", Path(__file__).with_name("shared-api-client.py")
)
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


def output(name: str, value: str) -> None:
    if "\n" in value or "\r" in value:
        raise api.ApiFailure("Invalid multiline workflow output; value withheld.")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as handle:
        handle.write(f"{name}={value}\n")


def repository() -> str:
    value = os.environ["GITHUB_REPOSITORY"]
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value):
        raise api.ApiFailure("Invalid GITHUB_REPOSITORY.")
    return value


def github(path: str, *, credential: str):
    return api.request_json(
        "GitHub",
        f"https://api.github.com/repos/{repository()}" + (f"/{path}" if path else ""),
        os.environ.get("GH_TOKEN", ""),
        credential=credential,
        read_only=True,
    )


def auth_mode(env) -> str:
    client = bool(env.get("AUTOMATION_APP_CLIENT_ID", "").strip())
    key = bool(env.get("AUTOMATION_APP_PRIVATE_KEY", "").strip())
    if client != key:
        raise api.ApiFailure(
            "Configure both AUTOMATION_APP_CLIENT_ID and AUTOMATION_APP_PRIVATE_KEY; no PAT fallback."
        )
    if client:
        return "app"
    if not env.get("GH_PAT", "").strip():
        raise api.ApiFailure(
            "Configure a GitHub App or renew GH_PAT before creating issues or PRs."
        )
    return "pat"


def preflight() -> None:
    mode = os.environ["AUTH_MODE"]
    if mode not in ("app", "pat"):
        raise api.ApiFailure("Unknown authentication mode.")
    credential = (
        "GitHub App installation/private key/permissions"
        if mode == "app"
        else "GH_PAT (renew repository secret)"
    )
    repo = github("", credential=credential)
    name = repo.get("full_name") if isinstance(repo, dict) else None
    if not isinstance(name, str) or name.lower() != repository().lower():
        raise api.ApiFailure("GitHub: repository identity check failed; no writes performed.")
    # Read visibility cannot prove a PAT has write permission; do not create a
    # disposable issue just to probe it. App permissions are requested at minting.
    for path in ("issues?per_page=1", "pulls?per_page=1"):
        if not isinstance(github(path, credential=credential), list):
            raise api.ApiFailure(
                "GitHub: invalid list response; body withheld. No writes performed."
            )
    result = api.request_json(
        "Linear",
        "https://api.linear.app/graphql",
        os.environ.get("LINEAR_API_KEY", ""),
        credential="LINEAR_API_KEY",
        payload={"query": "query { viewer { id } }"},
        read_only=True,
    )
    viewer = api.linear_data(result).get("viewer")
    if not isinstance(viewer, dict) or not viewer.get("id"):
        raise api.ApiFailure("Linear: viewer identity check failed; no writes performed.")
    output("validated", "true")
    print(
        f"Credential preflight passed ({mode}); repository reads and Linear viewer checked, no writes performed."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("select-auth", "preflight"))
    args = parser.parse_args()
    try:
        if args.command == "select-auth":
            mode = auth_mode(os.environ)
            output("mode", mode)
            if mode == "pat":
                print(
                    "PAT compatibility mode: configure a GitHub App to remove personal-token expiry dependency."
                )
        else:
            preflight()
    except api.ApiFailure as error:
        print(f"::error::{error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
