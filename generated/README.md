# generated/

Build artifacts emitted by CI (do not hand-edit as source of truth):

- JSON Schema
- docs
- later: OWL / SKOS exports from LinkML

Source of truth remains LinkML under `schema/` and term sets under `taxonomy/`.

`ocsf-discovery.schema.json` is the exception: it is written by hand, to match LinkML `Fact` and `ocsf/README.md`. Its `ontology_version` is stamped from `schema/ontology.yaml` by `scripts/sync-version.py`, so do not edit that field by hand. `tests/` checks it against the LinkML model and fails CI on version drift.
