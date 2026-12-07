"""Bounded retries for reads; never repeat a possibly successful mutation."""

from __future__ import annotations

import json
import socket
import sys
import time
import urllib.error
import urllib.request


class ApiFailure(RuntimeError):
    """A diagnostic safe to show in Actions logs and summaries."""


def retry_delay(headers, attempt: int) -> float:
    try:
        value = float(headers.get("Retry-After", ""))
        return max(0.0, min(value, 10.0)) if value == value else 2**attempt
    except (TypeError, ValueError):
        return float(2**attempt)


def request_json(
    service: str,
    url: str,
    token: str,
    *,
    credential: str,
    payload: dict | None = None,
    read_only: bool = False,
):
    if not token.strip():
        raise ApiFailure(f"{service}: {credential} is missing; configure it before retrying.")
    headers = {
        "Authorization": f"Bearer {token}" if service == "GitHub" else token,
        "Accept": "application/vnd.github+json" if service == "GitHub" else "application/json",
    }
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    if data is not None:
        headers["Content-Type"] = "application/json"
    if service == "GitHub":
        headers["X-GitHub-Api-Version"] = "2022-11-28"
    request = urllib.request.Request(url, data=data, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            status = error.code
            delay = retry_delay(error.headers or {}, attempt)
            error.close()
            if status in (401, 403):
                kind = "authentication" if status == 401 else "permission/access"
                raise ApiFailure(
                    f"{service} HTTP {status}: {kind} failed. Check {credential}; "
                    "no automatic retry and no credential fallback. Response body withheld."
                ) from None
            transient = status == 429 or 500 <= status <= 599
            if read_only and transient and attempt < 2:
                print(f"{service} HTTP {status}: retrying read ({attempt + 1}/2).", file=sys.stderr)
                time.sleep(delay)
                continue
            outcome = (
                ""
                if read_only
                else " Mutation outcome may be unknown; rerun the same branch to reconcile."
            )
            raise ApiFailure(f"{service} HTTP {status}; response body withheld.{outcome}") from None
        except (urllib.error.URLError, TimeoutError, socket.timeout):
            if read_only and attempt < 2:
                print(
                    f"{service}: retrying read after connection failure ({attempt + 1}/2).",
                    file=sys.stderr,
                )
                time.sleep(2**attempt)
                continue
            outcome = (
                ""
                if read_only
                else " Mutation outcome may be unknown; rerun the same branch to reconcile."
            )
            raise ApiFailure(f"{service}: network request failed.{outcome}") from None
        except (ValueError, UnicodeDecodeError):
            outcome = (
                "" if read_only else " Mutation outcome may be unknown; reconcile before retrying."
            )
            raise ApiFailure(f"{service}: invalid JSON response; body withheld.{outcome}") from None


def linear_data(body: dict) -> dict:
    if not isinstance(body, dict) or body.get("errors") or not isinstance(body.get("data"), dict):
        raise ApiFailure(
            "Linear: GraphQL request rejected; check LINEAR_API_KEY and workspace access. Body withheld."
        )
    return body["data"]
