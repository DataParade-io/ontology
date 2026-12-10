# [0.8.0](https://github.com/DataParade-io/ontology/compare/v0.7.0...v0.8.0) (2026-12-10)


### Features

* **schema:** add Threat and ControlEvidence for STRIDE threat records (DATAP-1010) ([8132b96](https://github.com/DataParade-io/ontology/commit/8132b96ae53ea55c173c5ad4939da05a404d1e5e))

# [0.7.0](https://github.com/DataParade-io/ontology/compare/v0.6.0...v0.7.0) (2026-12-09)


### Features

* **schema:** Rule class and fact-to-rule provenance (DATAP-1005) ([6eb3f5e](https://github.com/DataParade-io/ontology/commit/6eb3f5ef2eeb7adb57e882bc212bfa759c26f656))

# [0.6.0](https://github.com/DataParade-io/ontology/compare/v0.5.0...v0.6.0) (2026-12-09)


### Features

* **schema:** add external_actor boundary kind (DATAP-913) ([d2beaf4](https://github.com/DataParade-io/ontology/commit/d2beaf4d32de31bfdf7685d3b279ac93897ac716))
* **schema:** trust_boundary node and inside edge (DATAP-913) ([cc3a607](https://github.com/DataParade-io/ontology/commit/cc3a6078aaab0d132537bce51e12bf1d7a76b990))
* **taxonomy:** add STRIDE, data action, DFD3 shape and boundary kind vocabularies (DATAP-1005) ([22eb4ce](https://github.com/DataParade-io/ontology/commit/22eb4ced9eb31b5548c9d49213082634b418d990))

# [0.5.0](https://github.com/DataParade-io/ontology/compare/v0.4.0...v0.5.0) (2026-12-01)


### Features

* **schema:** align provenance with W3C PROV-O (DATAP-952) ([#3](https://github.com/DataParade-io/ontology/issues/3)) ([037fb49](https://github.com/DataParade-io/ontology/commit/037fb49e9d5df00f598430a98adc807b679aa050))

# [0.4.0](https://github.com/DataParade-io/ontology/compare/v0.3.0...v0.4.0) (2026-11-30)


### Features

* **taxonomy:** DataCategory values are W3C DPV concepts (DATAP-961) ([#2](https://github.com/DataParade-io/ontology/issues/2)) ([54815a3](https://github.com/DataParade-io/ontology/commit/54815a31e5a1b5e810be59d894cb89a6a4020307))

# Changelog

## 0.3.0 — DATAP-696

**OCSF Architecture Discovery extension** — wire format for Discoveries in OCSF lake/interchange (OCSF base **1.7.0**).

### Added

- `ocsf/` — extension manifest (`extension/dataparade_discovery.json`), pins (`pin.yaml`), README (field table + Finding↔Discovery join rules)
- `generated/ocsf-discovery.schema.json` — JSON Schema for Architecture Discovery records (`class_uid` 900101)
- Architecture category `9001` / class `900101` — distinct from OCSF Finding category `2`

### Unchanged

- LinkML `Discovery` / `Finding` classes in `schema/core.yaml` (semantic model from 0.2.0)
- Taxonomy enums

## 0.2.0 — DATAP-684

**Discovery reshape** per [DATAP-681](https://dataparade.atlassian.net/browse/DATAP-681): sourced assertion of a graph fact (not scanner-only).

### Added

- `DiscoverySource` enum: `scan` | `cloud` | `interview` (immutable after create)
- Discovery fields: `asserted_at`, `asserts`, `asserted_slot`, `asserted_value`, interview review/evidence (`raw_evidence_ref`, `reviewer`, `reviewed_at`, `brief_sha`, `skill_sha`), `supersedes`
- `asserted_by` on `Evidenced` mixin (entity/edge → Discoveries)

### Changed

- `Discovery` description: sourced assertion of a graph fact; entities stay entities
- `Discovery.source` (via slot_usage): required immutable `DiscoverySource` (distinct from `Association.source` endpoints)
- Renamed `evidenced_by` → `asserted_by` on `Evidenced` (breaking)

### Unchanged

- `Finding` (OCSF) — distinct from Discovery
- No instance migration in this release

## 0.1.0

Foundation schema ([DATAP-641](https://dataparade.atlassian.net/browse/DATAP-641)).
