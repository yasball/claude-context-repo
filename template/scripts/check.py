#!/usr/bin/env python3
"""Check the context repository before a push. Needs only Python 3.

Finds index lines that are too long, days missing from the index, links that lead nowhere,
and text that looks like a secret. It cannot find every secret, so read what you commit.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTEXT = ROOT / "context"
LIMIT = 200
LINE = re.compile(r"^- \[(\d{4}-\d{2}-\d{2})\]\(([^)]+)\)[:\s]*(.*)$")
SECRETS = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bsk-[A-Za-z0-9_-]{20,}|\bgh[pousr]_[A-Za-z0-9]{30,}"
    r"|\bgithub_pat_\w{30,}|\bglpat-[\w-]{20,}|\bAKIA[0-9A-Z]{16}\b|\bxox[abprs]-[\w-]{10,}"
)


def main() -> int:
    problems = []
    index = CONTEXT / "INDEX.md"
    if not index.exists():
        print("context/INDEX.md is missing")
        return 1

    days = []
    for number, line in enumerate(index.read_text(encoding="utf-8").splitlines(), 1):
        match = LINE.match(line)
        if not match:
            continue
        day, link, summary = match.groups()
        days.append(day)
        if len(summary) > LIMIT:
            problems.append(f"INDEX.md:{number}: {len(summary)} characters, the limit is {LIMIT}")
        if not (CONTEXT / link).exists():
            problems.append(f"INDEX.md:{number}: the link leads nowhere: {link}")
    if days != sorted(days, reverse=True):
        problems.append("INDEX.md: days are not sorted, the newest must be first")
    for day in sorted({d for d in days if days.count(d) > 1}):
        problems.append(f"INDEX.md: {day} has more than one line")

    for folder in sorted(CONTEXT.glob("[0-9]*/[0-9]*/[0-9]*-[0-9]*-[0-9]*")):
        if not (folder / "day.md").exists():
            problems.append(f"{folder.relative_to(ROOT)}: day.md is missing")
        if folder.name not in days:
            problems.append(f"{folder.name}: the day is not in INDEX.md")

    for file in ROOT.rglob("*"):
        if ".git" in file.relative_to(ROOT).parts or not file.is_file() or file.stat().st_size > 5_000_000:
            continue
        text = file.read_text(encoding="utf-8", errors="ignore")
        for number, line in enumerate(text.splitlines(), 1):
            if SECRETS.search(line):
                problems.append(f"{file.relative_to(ROOT)}:{number}: looks like a secret")

    print("\n".join(problems) if problems else f"OK: {len(days)} days in the index")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
