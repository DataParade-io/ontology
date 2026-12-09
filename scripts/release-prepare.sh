#!/usr/bin/env bash
# Called by semantic-release (@semantic-release/exec, prepare step).
# Sets the schema version, regenerates the reference docs, and zips them for
# the GitHub release. docs/reference and schema/ontology.yaml are committed by
# @semantic-release/git; dist/*.zip is attached by @semantic-release/github.
# Usage: scripts/release-prepare.sh 0.6.0
set -euo pipefail
cd "$(dirname "$0")/.."
v="${1:?usage: release-prepare.sh <version>}"
scripts/set-version.sh "$v"
scripts/gen-docs.sh
mkdir -p dist
rm -f "dist/ontology-docs-$v.zip"
(cd docs && zip -qr "../dist/ontology-docs-$v.zip" reference)
