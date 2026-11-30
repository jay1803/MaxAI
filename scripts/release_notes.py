#!/usr/bin/env python3
"""Release helper for the site. Standard library only.

  release_notes.py pending        List pull requests merged since the last
                                  release, and suggest the next version.
  release_notes.py detect         For CI: print version=<newest changelog
                                  version> and publish=true|false (false when
                                  that version is already tagged).
  release_notes.py notes VERSION  Print the changelog section for VERSION.

Versions are dates, YYYY.MM.DD, with .2, .3 for a second release on one day.
Tags are the version with a "v" prefix.
"""
from __future__ import annotations

import datetime
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "docs" / "changelog.md"
VERSION_RE = re.compile(r"^\d{4}\.\d{2}\.\d{2}(?:\.\d+)?$")
HEADING_RE = re.compile(r"^## (\S+)\s*$")


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def sections() -> list[tuple[str, list[str]]]:
    found: list[tuple[str, list[str]]] = []
    for line in CHANGELOG.read_text(encoding="utf-8").splitlines():
        match = HEADING_RE.match(line)
        if match:
            found.append((match.group(1), []))
        elif found:
            found[-1][1].append(line)
    return found


def newest_version() -> str:
    found = sections()
    if not found:
        sys.exit("docs/changelog.md has no '## <version>' section")
    version = found[0][0]
    if not VERSION_RE.match(version):
        sys.exit(f"newest changelog heading '{version}' is not a YYYY.MM.DD version")
    return version


def last_tag() -> str:
    return git("describe", "--tags", "--abbrev=0", "--match", "v*")


def cmd_pending() -> None:
    tag = last_tag()
    head = "origin/main" if git("rev-parse", "--verify", "-q", "origin/main") else "HEAD"
    span = f"{tag}..{head}" if tag else head
    log = git("log", "--first-parent", "--format=%h %s", span)
    print(f"Last release: {tag or '(none)'}")
    print(f"Merged since then ({span}):")
    print(log or "  nothing")
    today = datetime.date.today().strftime("%Y.%m.%d")
    taken = {t.removeprefix("v") for t in git("tag", "--list", f"v{today}*").split()}
    version, n = today, 1
    while version in taken:
        n += 1
        version = f"{today}.{n}"
    print(f"Suggested next version: {version}")


def cmd_detect() -> None:
    version = newest_version()
    tagged = bool(git("rev-parse", "--verify", "-q", f"refs/tags/v{version}"))
    print(f"version={version}")
    print(f"publish={'false' if tagged else 'true'}")


def cmd_notes(version: str) -> None:
    if not VERSION_RE.match(version):
        sys.exit(f"'{version}' is not a YYYY.MM.DD version")
    for name, body in sections():
        if name == version:
            print("\n".join(body).strip())
            return
    sys.exit(f"no '## {version}' section in docs/changelog.md")


def main(argv: list[str]) -> None:
    if argv[:1] == ["pending"] and len(argv) == 1:
        cmd_pending()
    elif argv[:1] == ["detect"] and len(argv) == 1:
        cmd_detect()
    elif argv[:1] == ["notes"] and len(argv) == 2:
        cmd_notes(argv[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
