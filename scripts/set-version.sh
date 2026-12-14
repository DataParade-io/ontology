#!/usr/bin/env bash
# Set the schema version in schema/ontology.yaml, then copy it into the OCSF
# artifacts that repeat it (scripts/sync-version.py).
# semantic-release calls this in its prepare step so the schema, the OCSF
# artifacts, the docs and the release tag all show the same version.
# Usage: scripts/set-version.sh 0.6.0
set -euo pipefail
cd "$(dirname "$0")/.."
v="${1:?usage: set-version.sh <version>}"
grep -q '^version: ' schema/ontology.yaml
sed -i.bak "s/^version: .*/version: $v/" schema/ontology.yaml
rm -f schema/ontology.yaml.bak
python3 scripts/sync-version.py
