"""Offline repository checks; no network access or API keys required.

The frontmatter reader supports the repository's single-line fields. It does
not evaluate general YAML or execute content.
"""

from __future__ import annotations

import datetime
import importlib.util
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("shared_guards", ROOT / ".agents/hooks/shared-guards.py")
if SPEC is None or SPEC.loader is None:
    raise ImportError("Cannot load shared guards")
guards = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guards)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
IMAGE_LINK = re.compile(r"!\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+[^)]*)?\)")
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".zip", ".pdf", ".woff", ".woff2", ".ttf", ".ico"}


def frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing opening frontmatter delimiter")
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line == "---":
            return fields
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, separator, value = line.partition(":")
        if not separator or key in fields:
            raise ValueError("invalid or duplicate frontmatter field")
        fields[key] = value.strip().strip('"\'')
    raise ValueError("missing closing frontmatter delimiter")


def check_paths(root: Path, paths: list[str]) -> list[str]:
    problems: list[str] = []
    post_fields: dict[str, dict[str, str]] = {}
    root = root.resolve()
    for rel in sorted(set(paths)):
        path = root / rel
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            problems.append(f"{rel}: symlinks and paths outside the repository are not allowed")
            continue
        if not path.is_file():
            continue
        if guards._is_env_file(rel):
            problems.append(f"{rel}: environment files must not be tracked")
            continue
        if path.suffix.lower() == ".png":
            with path.open("rb") as image:
                if image.read(8) != PNG_SIGNATURE:
                    problems.append(f"{rel}: invalid PNG signature")
        if path.suffix.lower() in BINARY_SUFFIXES:
            continue
        raw = path.read_bytes()
        if b"\0" in raw:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            problems.append(f"{rel}: text must be UTF-8")
            continue
        for kind, line in guards.secrets.find_secrets(text):
            problems.append(f"{rel}:{line}: possible {kind} (value withheld)")
        is_post = re.fullmatch(r"posts/\d{4}/\d{2}/#[0-9]{3}_[^/]+/index\.(?:ko|en)\.md", rel)
        if rel.startswith("posts/") and path.name.startswith("index.") and path.suffix == ".md" and not is_post:
            problems.append(f"{rel}: use posts/YYYY/MM/#NNN_slug/index.ko.md or index.en.md")
        if not is_post:
            continue
        try:
            fields = frontmatter(text)
            missing = {"title", "description", "tags", "date", "status"} - fields.keys()
            if missing:
                raise ValueError(f"missing fields: {', '.join(sorted(missing))}")
            if not all(fields[key] for key in ("title", "description", "tags")):
                raise ValueError("title, description and tags must not be empty")
            if fields["status"] not in {"draft", "published"}:
                raise ValueError("status must be draft or published")
            datetime.date.fromisoformat(fields["date"])
            if len(fields["description"].encode("utf-8")) > guards.DESCRIPTION_MAX_BYTES:
                raise ValueError("description exceeds 140 UTF-8 bytes")
            post_fields[rel] = fields
        except ValueError as exc:
            problems.append(f"{rel}: {exc}")
        if guards.LOWER_DEX.search(text):
            problems.append(f"{rel}: dex numbers must use uppercase NO.")
        sibling = rel.replace("index.ko.md", "index.en.md") if rel.endswith("index.ko.md") else rel.replace("index.en.md", "index.ko.md")
        if not (root / sibling).is_file():
            problems.append(f"{rel}: missing language pair {sibling}")
        for match in IMAGE_LINK.finditer(text):
            target = match.group(1) or match.group(2)
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            image_path = (path.parent / unquote(parsed.path)).resolve()
            if not image_path.is_relative_to(root) or not image_path.is_file():
                problems.append(f"{rel}: missing or out-of-repository image {target}")
    for rel, fields in post_fields.items():
        if not rel.endswith("index.ko.md"):
            continue
        sibling = post_fields.get(rel.replace("index.ko.md", "index.en.md"))
        if sibling and any(fields[key] != sibling[key] for key in ("date", "status")):
            problems.append(f"{rel}: Korean and English date/status differ")
    return problems


def main() -> int:
    paths = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, check=True, capture_output=True,
    ).stdout.decode("utf-8").split("\0")
    problems = check_paths(ROOT, [path for path in paths if path])
    for problem in problems:
        print(problem)
    if problems:
        print(f"Repository checks failed: {len(problems)} problem(s).")
        return 1
    print("Repository checks passed: secret patterns, post metadata, language pairs, images.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
