"""git pre-commit / pre-push adapter for shared-guards.py.

Applies to every committer (Claude, Codex, any other agent, and humans) once
The hook installer points core.hooksPath at
.agents/hooks/git. Git cannot prompt, so only "deny" results block here. A human
can bypass a deliberate exception with --no-verify; agents are denied that flag
by their own adapters and by .agents/rules/shared-authority.md.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

_GUARDS_PATH = Path(__file__).with_name("shared-guards.py")
_SPEC = importlib.util.spec_from_file_location("shared_guards", _GUARDS_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError(f"Cannot load shared guards from {_GUARDS_PATH}")
guards = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(guards)

ZERO = "0" * 40


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], capture_output=True, text=True, encoding="utf-8",
        check=True, timeout=30,
    ).stdout


def pre_commit() -> list[str]:
    problems = []
    entries = git("diff", "--cached", "--name-status", "--no-renames", "-z").split("\0")
    has_head = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD"], capture_output=True,
    ).returncode == 0
    for status, rel in zip(entries[0::2], entries[1::2]):
        if status.startswith("D"):
            continue
        # Read the index, not the working tree; -z preserves Korean filenames,
        # spaces and tabs instead of Git's quoted-path presentation.
        staged = subprocess.run(
            ["git", "show", f":{rel}"], capture_output=True, check=True, timeout=30,
        ).stdout
        new_text = "" if b"\0" in staged else staged.decode("utf-8", errors="replace")
        modifies_existing = status.startswith(("M", "T"))
        old_text = ""
        if has_head and rel.endswith(".md") and modifies_existing:
            old_text = git("show", f"HEAD:{rel}")
        result = guards.check_file_change(rel, new_text, old_text, overwrites_existing=modifies_existing)
        if result and result[0] == "deny":
            problems.append(f"{rel}: {result[1]}")
    return problems


def pre_push() -> list[str]:
    problems = []
    for line in sys.stdin.read().splitlines():
        _local_ref, local_sha, remote_ref, remote_sha = line.split()
        if not remote_ref.startswith("refs/heads/"):
            continue  # tags are released by the user by hand
        branch = remote_ref.removeprefix("refs/heads/")
        if branch in guards.PROTECTED_BRANCHES:
            problems.append(f"{branch}: changes only through PRs (feat/* → develop → main).")
        elif local_sha != ZERO and remote_sha != ZERO:
            ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", remote_sha, local_sha])
            if ancestor.returncode != 0:
                problems.append(f"{branch}: non-fast-forward (force) push rewrites shared history.")
    return problems


if __name__ == "__main__":
    stage = sys.argv[1]
    if stage not in {"pre-commit", "pre-push"}:
        raise SystemExit("Expected pre-commit or pre-push")
    try:
        problems = pre_commit() if stage == "pre-commit" else pre_push()
    except (subprocess.SubprocessError, OSError, ValueError) as exc:
        # Do not include subprocess output: it can contain staged secrets.
        print(f"[{stage}] inspection failed ({type(exc).__name__}); nothing was approved.", file=sys.stderr)
        sys.exit(1)
    if problems:
        print(f"[{stage}] blocked by .agents/hooks:", file=sys.stderr)
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        sys.exit(1)
