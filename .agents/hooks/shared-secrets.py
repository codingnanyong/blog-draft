"""Offline, high-confidence secret checks. Never return the matched value.

These checks cover known token formats and private key headers, not arbitrary
passwords or Git history. GitHub secret scanning remains a separate control.
"""

from __future__ import annotations

import re

PATTERNS = (
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{60,}\b")),
    ("Slack webhook", re.compile(r"https://hooks\.slack\.com/services/[A-Za-z0-9]+/[A-Za-z0-9]+/[A-Za-z0-9]+")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[A-Za-z0-9_-]{35}\b")),
)


def find_secrets(text: str) -> list[tuple[str, int]]:
    return [
        (kind, text.count("\n", 0, match.start()) + 1)
        for kind, pattern in PATTERNS
        for match in pattern.finditer(text)
    ]
