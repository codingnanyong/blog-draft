"""Codex PreToolUse adapter for the shared policy.

Codex uses canonical Bash/apply_patch inputs. Unlike Claude, it does not
support permissionDecision=ask; approval reminders are advisory context.
Host permissions and the user's authorization remain authoritative.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("shared_guards", Path(__file__).with_name("shared-guards.py"))
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load shared guards")
guards = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guards)
ROOT = Path(__file__).resolve().parents[2]


def check_patch(patch: str, cwd: str) -> tuple[str, str] | None:
    changes: list[tuple[str, list[str], list[str], bool]] = []
    current = None
    for line in patch.splitlines():
        header = re.match(r"\*\*\* (Add|Update|Delete) File: (.+)", line)
        if header:
            current = None
            kind, raw_path = header.groups()
            path = (Path(cwd) / raw_path).resolve()
            try:
                rel = path.relative_to(ROOT).as_posix()
            except ValueError:
                continue
            changes.append((rel, [], [], kind == "Update"))
            current = changes[-1]
        elif current and line.startswith("*** Move to: "):
            target = (Path(cwd) / line.removeprefix("*** Move to: ")).resolve()
            try:
                rel = target.relative_to(ROOT).as_posix()
            except ValueError:
                continue
            changes.append((rel, [], [], target.exists()))
            current = changes[-1]
        elif current and line.startswith("+"):
            current[1].append(line[1:])
        elif current and line.startswith("-"):
            current[2].append(line[1:])
    approval = None
    for rel, added, removed, overwrites in changes:
        result = guards.check_file_change(rel, "\n".join(added), "\n".join(removed), overwrites_existing=overwrites)
        if result:
            if result[0] == "deny":
                return result
            approval = result
    return approval


def evaluate(payload: dict) -> dict:
    tool = payload.get("tool_name")
    tool_input = payload.get("tool_input") or {}
    cwd = payload.get("cwd") or str(ROOT)
    command = tool_input.get("command", "")
    if tool == "Bash":
        result = guards.check_command(command, cwd)
    elif tool == "apply_patch":
        result = check_patch(command, cwd)
    else:
        result = None
    if not result:
        return {}
    decision, reason = result
    output = {"hookEventName": "PreToolUse"}
    if decision == "deny":
        output.update(permissionDecision="deny", permissionDecisionReason=reason)
    else:
        output["additionalContext"] = f"Repository policy requires the user's explicit go-ahead: {reason} Check the conversation before proceeding."
    return {"hookSpecificOutput": output}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(evaluate(json.load(sys.stdin)), ensure_ascii=False))
