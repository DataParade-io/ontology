#!/usr/bin/env python3
"""Copy the ontology version from schema/ontology.yaml into the files that repeat it.

schema/ontology.yaml `version:` is the single source of truth. The OCSF Architecture
Discovery artifacts repeat it because their consumers read them without LinkML.

Usage:
  scripts/sync-version.py           rewrite the files in place
  scripts/sync-version.py --check   exit 1 and list the files that disagree

Standard library only, so the release job can run it before anything is installed.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "schema" / "ontology.yaml"

# (file, pattern) pairs. Each pattern has exactly one group: the version text.
TARGETS: list[tuple[str, re.Pattern[str]]] = [
    (
        "generated/ocsf-discovery.schema.json",
        re.compile(r'("ontology_version":\s*\{\s*"const":\s*")([^"]*)(")'),
    ),
    (
        "ocsf/pin.yaml",
        re.compile(r'^(linkml_ontology_version:\s*")([^"]*)(")', re.M),
    ),
    (
        "ocsf/extension/dataparade_discovery.json",
        re.compile(r'("linkml_ontology_version":\s*")([^"]*)(")'),
    ),
]


def ontology_version(root: Path = ROOT) -> str:
    match = re.search(r"^version:\s*(\S+)\s*$", (root / "schema" / "ontology.yaml").read_text(), re.M)
    if not match:
        raise SystemExit("schema/ontology.yaml has no top-level version:")
    return match.group(1).strip("'\"")


def sync(root: Path = ROOT, check: bool = False) -> list[str]:
    """Return the files whose version differs (check) or was rewritten (no check)."""
    version = ontology_version(root)
    changed: list[str] = []
    for rel, pattern in TARGETS:
        path = root / rel
        text = path.read_text()
        matches = pattern.findall(text)
        if len(matches) != 1:
            raise SystemExit(f"{rel}: expected one ontology version field, found {len(matches)}")
        if matches[0][1] == version:
            continue
        changed.append(f"{rel}: {matches[0][1]} (expected {version})")
        if not check:
            path.write_text(pattern.sub(lambda m: f"{m.group(1)}{version}{m.group(3)}", text))
    return changed


def main(argv: list[str]) -> int:
    check = "--check" in argv
    changed = sync(check=check)
    if check and changed:
        print("Ontology version drift; run scripts/sync-version.py:", *changed, sep="\n  ")
        return 1
    for line in changed:
        print(f"updated {line}")
    if not changed:
        print(f"All version fields match {ontology_version()}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
