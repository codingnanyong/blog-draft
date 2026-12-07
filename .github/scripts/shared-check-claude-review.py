"""Require an actual successful Claude execution, without printing its contents."""

from __future__ import annotations

import json
import os
from pathlib import Path
import sys


def validate_execution(filename: str, runner_temp: str) -> None:
    if not filename or not runner_temp:
        raise ValueError("Claude execution evidence is missing; a skipped action is not a review.")
    path = Path(filename).resolve()
    if not path.is_relative_to(Path(runner_temp).resolve()) or not path.is_file():
        raise ValueError("Claude execution evidence must be a file in RUNNER_TEMP.")
    try:
        turns = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeError):
        raise ValueError("Claude execution evidence is unreadable; contents withheld.") from None
    if not isinstance(turns, list):
        raise ValueError("Claude execution evidence has an unexpected format.")
    results = [turn for turn in turns if isinstance(turn, dict) and turn.get("type") == "result"]
    if not results:
        raise ValueError("Claude did not produce a completion result.")
    result = results[-1]
    if result.get("subtype") != "success" or result.get("is_error") is not False:
        raise ValueError("Claude execution did not complete successfully; contents withheld.")


if __name__ == "__main__":
    try:
        validate_execution(os.environ.get("CLAUDE_EXECUTION_FILE", ""), os.environ.get("RUNNER_TEMP", ""))
    except ValueError as error:
        print(f"::error::{error}", file=sys.stderr)
        sys.exit(1)
    print("Verified an actual successful Claude execution.")
